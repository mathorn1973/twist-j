#!/usr/bin/env python3
"""NON-CANONICAL: local residue classes and row-attachment limits of H3.

Integer arithmetic in (1,rho,rho^2,rho^3). No upstream imports, no network.
The finite checks audit the accompanying universal algebraic proofs.
"""

from collections import Counter, defaultdict
from itertools import product
import json

Z = (0, 0, 0, 0)
O = (1, 0, 0, 0)
R = (0, 1, 0, 0)
J = (1, 1, 0, 0)
I = (0, -1, 0, -1)
LAM = (1, 0, 0, -1)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def sub(a, b):
    return add(a, neg(b))


def scale(n, a):
    return tuple(n*x for x in a)


def mul(a, b):
    c = [0]*5
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[(i+j) % 5] += x*y
    return tuple(c[i]-c[4] for i in range(4))


def powr(a, n):
    b = O
    for _ in range(n):
        b = mul(b, a)
    return b


def conj(a):
    c = [0]*5
    for i, x in enumerate(a):
        c[-i % 5] += x
    return tuple(c[i]-c[4] for i in range(4))


def h(a):
    return mul(a, conj(a))


def q(a):
    n = 5*sum(x*x for x in a)-sum(a)**2
    assert n % 2 == 0
    return n//2


def even(a):
    return all(x % 2 == 0 for x in a)


def half(a):
    assert even(a)
    return tuple(x//2 for x in a)


def res(a):
    return sum(a) % 5


def parity(a):
    return tuple(x % 2 for x in a)


def contact(a, b, backwards=False):
    if not even(sub(a, b)):
        return a, b
    center = half(add(a, b))
    gap = mul(conj(R) if backwards else R, half(sub(a, b)))
    return add(center, gap), sub(center, gap)


def collision(cell):
    a, b, c, e = cell
    if not even(sub(a, b)) or not even(sub(c, e)):
        return cell, 0
    m, n = half(add(a, b)), half(add(c, e))
    d, f = half(sub(a, b)), half(sub(c, e))
    tag = 0
    if d != Z and h(f) == mul(h(J), h(d)):
        d, f, tag = mul(J, d), mul(I, f), 1
    elif f != Z and h(d) == mul(h(J), h(f)):
        d, f, tag = mul(I, d), mul(J, f), 2
    return (add(m, d), sub(m, d), add(n, f), sub(n, f)), tag


def transport(field, p, nx, ny, backwards=False):
    out = [list(c) for c in field]
    for rail in range(4):
        if rail == 3:
            edges = [(((p+2*k) % nx)*ny+y, ((p+2*k+1) % nx)*ny+y)
                     for k in range(nx//2) for y in range(ny)]
        else:
            edges = [(x*ny+(p+2*k) % ny, x*ny+(p+2*k+1) % ny)
                     for x in range(nx) for k in range(ny//2)]
        for u, v in edges:
            out[u][rail], out[v][rail] = contact(field[u][rail], field[v][rail], backwards)
    return tuple(tuple(c) for c in out)


def tick(field, p, nx, ny):
    mid = transport(field, p, nx, ny)
    values = tuple(collision(c) for c in mid)
    return mid, tuple(x[0] for x in values), tuple(x[1] for x in values)


def undo(field, new_p, nx, ny):
    before_b = tuple(collision(c)[0] for c in field)
    return transport(before_b, 1-new_p, nx, ny, True), 1-new_p


def account(field):
    M = S = H = Z
    Q = 0
    for a, b, c, e in field:
        M, S = add(M, add(a, b)), add(S, add(c, e))
        for w in (a, b, c, e):
            H, Q = add(H, h(w)), Q+q(w)
    return M, S, H, Q


def label_res(values):
    a, b, c, e = values
    m, n = 3*(a+b) % 5, 3*(c+e) % 5
    D, F = (a-b) % 5, (c-e) % 5
    if (D*D+F*F) % 5 != 0 or (D == 0 and F == 0):
        return 'fixed', m, n, D, F
    return 'four', m, n, D*F % 5


def label(cell):
    return label_res(tuple(res(w) for w in cell))


def cone(cell):
    D, F = res(sub(cell[0], cell[1])), res(sub(cell[2], cell[3]))
    return (D*D+F*F) % 5 == 0


def make_seed(d, k):
    field = []
    for x in range(4):
        for y in range(2):
            clk = scale(-2 if x == 0 else 2 if x == 2 else 0, O)
            corr = scale(2 if x == 0 else -2 if x == 2 else 0, powr(R, k)) if y == 0 else Z
            field.append((d, neg(d), clk, corr))
    return tuple(field)


def source_part(field, ny):
    return tuple(field[x*ny+y] for x in range(4) for y in range(2))


def added_part(field, ny):
    return tuple(field[x*ny+y] for x in range(4) for y in range(2, ny))


def extend(original, ny, prepare):
    return tuple(original[x*2+y] if y < 2 else prepare(x, y)
                 for x in range(4) for y in range(ny))


def audit_local():
    classes = defaultdict(list)
    possible = 0
    lift_checks = 0
    blocked_lifts = 0
    active_lift_checks = 0
    for r in product(range(5), repeat=4):
        classes[label_res(r)].append(r)
        a, b, c, e = r
        D, F = (a-b) % 5, (c-e) % 5
        isotropic = (D*D+F*F) % 5 == 0
        possible += isotropic
        for n in range(4):
            words = tuple(add(scale(v, O), mul(LAM, (n+i, 2*n-i, i*i-n, n*i)))
                          for i, v in enumerate(r))
            new, tag = collision(words)
            assert tuple(res(w) for w in words) == r
            assert label(new) == label(words)
            assert account((new,)) == account((words,))
            assert collision(new)[0] == words
            assert not tag or isotropic
            if not isotropic:
                assert tag == 0
                blocked_lifts += 1
            lift_checks += 1
        if not isotropic:
            continue
        m, n = scale(3*(a+b) % 5, O), scale(3*(c+e) % 5, O)
        if D == F == 0:
            d, f = LAM, mul(J, LAM)
            words = add(m,d), sub(m,d), add(n,f), sub(n,f)
            assert tuple(res(w) for w in words) == r
            assert collision(words)[1] == 1
            active_lift_checks += 1
            continue
        # Both directed residue edges are realized by exact integer lifts.
        for branch in (1, 2):
            if branch == 1:
                d = scale(3*D % 5, O)
                f = mul(J, d)
                if 2*res(f) % 5 != F:
                    f = neg(f)
            else:
                f = scale(3*F % 5, O)
                d = mul(J, f)
                if 2*res(d) % 5 != D:
                    d = neg(d)
            words = add(m,d), sub(m,d), add(n,f), sub(n,f)
            new, tag = collision(words)
            assert tuple(res(w) for w in words) == r
            assert tag == branch and label(new) == label(words)
            expected_D = (2 if branch == 1 else 3)*D % 5
            expected_F = (3 if branch == 1 else 2)*F % 5
            assert res(sub(new[0],new[1])) == expected_D
            assert res(sub(new[2],new[3])) == expected_F
            active_lift_checks += 1
    census = Counter(map(len, classes.values()))
    assert possible == 225 and len(classes) == 475
    assert census == {1:425, 4:50}
    return {'residue_quadruples': 625, 'permanently_B_forbidden_quadruples': 400,
            'possibly_B_active_quadruples': possible, 'local_classes': len(classes),
            'class_size_census': dict(census), 'generic_integer_lifts': lift_checks,
            'blocked_lifts_checked': blocked_lifts, 'exact_active_edge_lifts': active_lift_checks}


def audit_extensions(materials):
    palette = (Z, O, neg(O), R, J, I, scale(2,O), scale(2,R), LAM,
               mul(J,J), mul(I,I), sub(O,R))
    def common(x,y):
        return tuple(palette[(3*x+y*(rail+1)+rail*rail) % len(palette)] for rail in range(4))
    checks = first_tick_groups = 0
    original_B = [0]*8
    added_B = 0
    blocked = tuple(i for i in range(8) if i not in (0,4))
    source_labels = {}
    for name,d in materials.items():
        f = make_seed(d,0)
        assert [i for i,c in enumerate(f) if cone(c)] == [0,4]
        source_labels[name] = [label(c) for c in f]
    for ny in (4,6):
        for name,d in materials.items():
            for p0 in (0,1):
                first_added = []
                for k in range(5):
                    field = extend(make_seed(d,k),ny,common)
                    labels = tuple(label(c) for c in field)
                    paid = account(field)
                    p = p0
                    for t in range(32):
                        mid,new,tags = tick(field,p,4,ny)
                        assert tuple(label(c) for c in mid) == labels
                        assert tuple(label(c) for c in new) == labels
                        assert all(res(a)==res(b) for c,e in zip(field,mid) for a,b in zip(c,e))
                        assert account(mid) == account(new) == paid
                        assert undo(new,1-p,4,ny) == (field,p)
                        for i in range(8):
                            x,y = divmod(i,2)
                            if i in blocked:
                                assert tags[x*ny+y] == 0
                            original_B[i] += bool(tags[x*ny+y])
                        added_B += sum(bool(tags[x*ny+y]) for x in range(4) for y in range(2,ny))
                        if t==0:
                            first_added.append(added_part(new,ny))
                        field,p = new,1-p
                        checks += 1
                assert len(set(first_added)) == 1
                first_tick_groups += 1
    return {'extension_runs': 60, 'ticks': checks, 'six_blocked_source_port_checks': 6*checks,
            'source_B_counts': original_B, 'added_B_events': added_B,
            'first_tick_phase_blind_groups': first_tick_groups,
            'source_local_classes': source_labels}


def audit_isolator(materials):
    material_parities = [set() for _ in range(4)]
    clock_parities = [set() for _ in range(4)]
    cases = []
    for name,d in materials.items():
        for k in range(5):
            for p0 in (0,1):
                f,p = make_seed(d,k),p0
                history = []
                T = 14 if name=='1' else 12
                for t in range(T):
                    mid,new,tags=tick(f,p,4,2)
                    assert all(f[i][r] == mid[i][r] for i in range(8) for r in range(3))
                    for field in (f,mid,new):
                        for x in range(4):
                            for y in range(2):
                                c=field[x*2+y]
                                material_parities[x].update((parity(c[0]),parity(c[1])))
                                clock_parities[x].add(parity(c[2]))
                    history.append((f,p,mid,new,tags))
                    f,p=new,1-p
                assert (f,p)==(make_seed(d,k),p0)
                cases.append((name,k,p0,history))
    unit_j=powr(R,3)
    assert q(unit_j)==2
    for x in range(4):
        assert Z not in material_parities[x]
        if x in (0,2):
            assert parity(unit_j) not in clock_parities[x]
        else:
            assert clock_parities[x]=={Z}
    checks=0
    accounts={}
    for ny in (4,6,8,10):
        def common(x,y):
            clk=scale(1 if x==0 else -1,unit_j) if x in (0,2) and y in (2,ny-1) else Z
            return Z,Z,clk,Z
        accounts[str(ny)]=account(tuple(common(x,y) for x in range(4) for y in range(2,ny)))
        assert accounts[str(ny)]==(Z,Z,scale(4,O),8)
        for name,k,p0,history in cases:
            field=extend(history[0][0],ny,common)
            original_added=added_part(field,ny)
            initial_account=account(field)
            for old,p,mid0,new0,tags0 in history:
                mid,new,tags=tick(field,p,4,ny)
                assert source_part(mid,ny)==mid0 and source_part(new,ny)==new0
                assert added_part(mid,ny)==added_part(new,ny)==original_added
                assert account(mid)==account(new)==initial_account
                field=new
                checks+=1
    for sign in (-1,1):
        assert contact(scale(2*sign,O),Z)[0]!=scale(2*sign,O)
        assert contact(Z,scale(2*sign,O))[1]!=scale(2*sign,O)
    nonzero_small=[w for w in product(range(-2,3),repeat=4) if w!=Z]
    assert min(q(w) for w in nonzero_small)==2
    return {'common_added_cells':'Only CLK(0,2)=CLK(0,ny-1)=+j and CLK(2,2)=CLK(2,ny-1)=-j; all other added words zero',
            'added_Q_minimum_in_declared_class':8,
            'minimum_scope':'row extensions preserving all original C cuts, including the first p=1 cut',
            'source_cut_parity_sets_material':[sorted(s) for s in material_parities],
            'source_cut_parity_sets_CLK':[sorted(s) for s in clock_parities],
            'additional_accounts_by_ny':accounts,'cases':120,'ticks':checks,
            'same_original_C_and_B_fields':True,'apparatus_fixed_at_every_cut':True,
            'scope':'exact autonomous isolation witness; no reading or recording'}


def main():
    assert mul(J,I)==O and powr(R,5)==O and res(LAM)==0
    materials={'1':O,'J2':mul(J,J),'J-2':mul(I,I)}
    output={'status':'PASS','scope':'NON-CANONICAL exact scoped obstructions, not RF-READ-L1 closure',
            'source_pin':'1317209e2fa3a8165513d9910f866e9348dc09e6',
            'basis':['1','rho','rho^2','rho^3'], 'local':audit_local(),
            'extensions':audit_extensions(materials), 'isolation':audit_isolator(materials)}
    print(json.dumps(output,indent=2,sort_keys=True))


if __name__=='__main__':
    main()
