"""Exact prospective native controls. Standard library only, no I/O on import."""
from collections import Counter


def ident(n):
    return tuple(tuple(int(i == k) for k in range(n)) for i in range(n))


def mul(a, b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) % 5
                       for col in zip(*b)) for row in a)


def power(a, n):
    out = ident(len(a))
    while n:
        if n & 1:
            out = mul(out, a)
        a = mul(a, a)
        n //= 2
    return out


def aff(perm, signs, offset, shear=None):
    a = [[0]*7 for _ in range(7)]
    for k in range(6):
        a[k][perm[k]] = signs[k] % 5
        a[k][6] = offset[k] % 5
    for row,col,val in (shear or ()):
        a[row][col] = (a[row][col] + val) % 5
    a[6][6] = 1
    return tuple(map(tuple,a))


def native_generators():
    p = tuple(range(6))
    return (
        aff((1,0,3,2,4,5),(1,)*6,(0,)*6),
        aff((2,3,0,1,4,5),(-1,)*6,(0,)*6),
        aff((2,3,0,1,4,5),(-1,)*6,(2,1,2,1,1,0),
            ((1,5,1),(3,5,-1))),
        aff(p,(-1,)*6,(2,1,3,4,1,1)),
        aff(p,(-1,)*6,(2,1,3,4,2,1)),
    )


def enclosure(a):
    permutations = ((0,1,2,3),(1,0,3,2),(2,3,0,1),(3,2,1,0))
    block = tuple(tuple(a[i][k] for k in range(4)) for i in range(4))
    diagonal = any(block == tuple(tuple((eps*int(k == p[i])) % 5
                                        for k in range(4)) for i in range(4))
                   for p in permutations for eps in (1,4))
    return (diagonal and all(a[i][4] == 0 for i in range(4))
            and all(a[i][k] == 0 for i in (4,5) for k in range(4))
            and a[4][5] == a[5][4] == 0
            and a[4][4] == a[5][5] and a[4][4] in (1,4)
            and a[6] == (0,0,0,0,0,0,1))


def audit_native():
    generators = native_generators()
    one = ident(7)
    assert all(mul(g,g) == one for g in generators)
    assert all(enclosure(g) for g in generators)
    rec = tuple(generators[i] for i in (1,3,4))
    found = {one}
    queue = [one]
    for g in queue:
        for h in rec:
            v = mul(g,h)
            if v not in found:
                found.add(v)
                queue.append(v)
                assert len(found) <= 100, 'recurrent order exceeds prediction'
    assert len(found) == 100
    assert all(enclosure(g) for g in found)
    linears = {tuple(tuple(g[i][k] for k in range(6)) for i in range(6))
               for g in found}
    translations = {tuple(g[i][6] for i in range(6)) for g in found
                    if all(g[i][k] == int(i == k)
                           for i in range(6) for k in range(6))}
    assert len(linears) == 4
    assert translations == {(0,0,0,0,q,r) for q in range(5) for r in range(5)}
    orders = Counter()
    for g in found:
        v = one
        for k in range(1,101):
            v = mul(v,g)
            if v == one:
                orders[k] += 1
                break
        else:
            raise AssertionError('missing order')
    assert all(k % 3 for k in orders)
    expected = ((3,4,(0,0,0,0,3,0)),
                (1,3,(0,0,0,0,3,3)),
                (1,4,(0,0,0,0,1,3)))
    for i,k,t in expected:
        comm = mul(mul(mul(generators[i],generators[k]),generators[i]),generators[k])
        assert comm == aff(tuple(range(6)),(1,)*6,t)
    # Modulo lambda, 1/2=3, rho=1, J=2 and J^-1=3.
    def cpair(rho):
        return tuple(tuple(x % 5 for x in row) for row in
                     ((3*(1+rho),3*(1-rho)),(3*(1-rho),3*(1+rho))))
    assert cpair(1) == ident(2)
    b = tuple(tuple((cpair(2)[i][k] if i<2 and k<2 else
                     cpair(3)[i-2][k-2] if i>=2 and k>=2 else 0)
                    for k in range(4)) for i in range(4))
    # Coordinates are (matter-center, radiation-center, d, f).
    change = ((3,3,0,0),(0,0,3,3),(3,2,0,0),(0,0,3,2))
    back = ((1,0,1,0),(1,0,4,0),(0,1,0,1),(0,1,0,4))
    assert mul(change,back) == ident(4)
    diag = tuple(tuple(([1,1,2,3][i] if i==k else 0) for k in range(4))
                 for i in range(4))
    assert mul(mul(change,b),back) == diag
    assert power(b,4) == ident(4)
    return {'native_generator_enclosure':'solvable 2,5 group',
            'recurrent_order':len(found),
            'recurrent_orders':{str(k):v for k,v in sorted(orders.items())},
            'linear_parts':len(linears),'translation_count':len(translations),
            'commutators':'three exact translations verified',
            'h3_mod_lambda':'C identity; B diagonal 1,1,2,3',
            'scope':'fixed words; guarded nonlinear actions not decided'}


def audit_regular(geometry):
    # Fresh coefficient operations, independent of geometry implementation.
    def add(a,b):
        return tuple(x+y for x,y in zip(a,b))
    def neg(a):
        return tuple(-x for x in a)
    def product(a,b):
        c=[0]*7
        for i,x in enumerate(a):
            for k,y in enumerate(b):
                c[i+k]+=x*y
        for i in range(6,3,-1):
            for k in range(1,5):
                c[i-k]-=c[i]
        return tuple(c[:4])
    zero=(0,0,0,0)
    unit=(1,0,0,0)
    def matrix(a,b):
        return (add(product(a[0],b[0]),product(a[1],b[2])),
                add(product(a[0],b[1]),product(a[1],b[3])),
                add(product(a[2],b[0]),product(a[3],b[2])),
                add(product(a[2],b[1]),product(a[3],b[3])))
    def inverse(g):
        return (g[3],neg(g[1]),neg(g[2]),g[0])
    def vector(g,v):
        return (add(product(g[0],v[0]),product(g[1],v[1])),
                add(product(g[2],v[0]),product(g[3],v[1])))
    # Serialized row-major 2x2 matrices in the declared power basis.
    group=tuple(tuple(tuple(e) for e in g) for g in geometry['group_matrices'])
    members=set(group)
    identity=(unit,zero,zero,unit)
    assert identity in members and len(members)==120
    for g in group:
        assert tuple(neg(e) for e in g) in members
    for v in ((unit,zero),(zero,unit)):
        encoded={g:vector(inverse(g),v) for g in group}
        assert encoded[identity] == v
        for coordinate in range(2):
            total=zero
            for value in encoded.values():
                total=add(total,value[coordinate])
            assert total == zero
        for h in group:
            indices={matrix(inverse(h),g) for g in group}
            assert indices == members
            for g in group:
                assert encoded[matrix(inverse(h),g)] == vector(inverse(g),vector(h,v))
    def q(a):
        return (5*sum(x*x for x in a)-sum(a)**2)//2
    j=(0,1,0,0)
    j4=(-1,-1,-1,-1)
    t=(j,unit,zero,j4)
    v=(zero,unit)
    before=sum(map(q,v))
    after=sum(map(q,vector(t,v)))
    assert (before,after)==(2,4)
    return {'regular_encoding_slots':240,'basis_intertwiner_checks':2*120*120,
            'complete_encoded_sum':'zero','permutation_accounts':'S,H,Q,residue histogram',
            'naive_spin_T_Q_before_after':[before,after],
            'native_implementation':'not supplied'}
