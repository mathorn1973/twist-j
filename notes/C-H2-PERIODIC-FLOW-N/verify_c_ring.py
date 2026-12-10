#!/usr/bin/env python3
"""NON-CANONICAL: funded 12-dimensional H3 ring and exact native currents.

New standalone five-circular-coefficient implementation of the published H3
law. No imports from a source or another helper's implementation.
Uses Python's standard library. Exploratory check, not a formal public gate.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product
import json


def canonical(v):
    last = v[4]
    return tuple(x-last for x in v)


Z = (0,0,0,0,0)
ONE = (1,0,0,0,0)
JROOT = (0,1,0,0,0)
RHO = (0,0,1,0,0)


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def neg(a):
    return tuple(-x for x in a)


def sub(a,b):
    return add(a,neg(b))


def scale(n,a):
    return tuple(n*x for x in a)


@lru_cache(maxsize=131072)
def mul(a,b):
    result = [0]*5
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            result[(i+j)%5] += x*y
    return canonical(result)


def conj(a):
    return canonical((a[0],a[4],a[3],a[2],a[1]))


def power(a,n):
    result = ONE
    for _ in range(n):
        result = mul(result,a)
    return result


J = add(ONE,RHO)
INVJ = (0,-1,-1,0,0)


@lru_cache(maxsize=131072)
def h(a):
    return mul(a,conj(a))


THETA = h(J)


def trace(a):
    return 5*a[0]-sum(a)


@lru_cache(maxsize=131072)
def q(a):
    numerator = 5*sum(x*x for x in a)-sum(a)**2
    assert numerator % 2 == 0
    answer = numerator//2
    assert 2*answer == trace(h(a)) and answer >= 0
    return answer


def even(a):
    return all(x%2 == 0 for x in a)


def half(a):
    assert even(a)
    return tuple(x//2 for x in a)


def rotate_pair(a,b,backward=False):
    if not even(sub(a,b)):
        return a,b,False
    center,difference = half(add(a,b)),half(sub(a,b))
    difference = mul(conj(RHO) if backward else RHO,difference)
    return add(center,difference),sub(center,difference),True


def local_b(cell):
    m0,m2,clk,corr = cell
    if not even(sub(m0,m2)) or not even(sub(clk,corr)):
        return cell,0
    d,f = half(sub(m0,m2)),half(sub(clk,corr))
    c,g = half(add(m0,m2)),half(add(clk,corr))
    tag = 0
    if d != Z and h(f)==mul(THETA,h(d)):
        d,f,tag = mul(J,d),mul(INVJ,f),1
    elif f != Z and h(d)==mul(THETA,h(f)):
        d,f,tag = mul(INVJ,d),mul(J,f),2
    return (add(c,d),sub(c,d),add(g,f),sub(g,f)),tag


def freeze(field):
    return tuple(tuple(cell) for cell in field)


def transport(field,p,nx,ny,backward=False):
    out = [list(cell) for cell in field]
    currents = []
    for rail in range(4):
        if rail == 3:
            pairs = [(((p+2*k)%nx)*ny+y,((p+2*k+1)%nx)*ny+y)
                     for y in range(ny) for k in range(nx//2)]
        else:
            pairs = [(x*ny+(p+2*k)%ny,x*ny+(p+2*k+1)%ny)
                     for x in range(nx) for k in range(ny//2)]
        for source,target in pairs:
            a,b,admit = rotate_pair(field[source][rail],field[target][rail],backward)
            out[source][rail],out[target][rail] = a,b
            dh = sub(h(b),h(field[target][rail]))
            dq = q(b)-q(field[target][rail])
            assert sub(h(a),h(field[source][rail]))==neg(dh)
            assert 2*dq==trace(dh) and dq%5==0
            currents.append((source,target,rail,dh,dq,admit))
    return freeze(out),tuple(currents)


def scatter(field):
    result = [local_b(cell) for cell in field]
    return freeze([x[0] for x in result]),tuple(x[1] for x in result)


def accounts(field):
    matter = radiation = hermitian = Z
    scalar = 0
    for m0,m2,clk,corr in field:
        matter = add(matter,add(m0,m2))
        radiation = add(radiation,add(clk,corr))
        for word in (m0,m2,clk,corr):
            hermitian = add(hermitian,h(word))
            scalar += q(word)
    assert trace(hermitian)==2*scalar
    return matter,radiation,hermitian,scalar


def site_q(field):
    return tuple(sum(q(word) for word in cell) for cell in field)


def step(field,p,nx,ny):
    after_c,currents = transport(field,p,nx,ny)
    after_b,tags = scatter(after_c)
    assert accounts(field)==accounts(after_c)==accounts(after_b)
    assert site_q(after_c)==site_q(after_b)
    delta = [0]*len(field)
    for source,target,rail,dh,dq,admit in currents:
        delta[source] -= dq
        delta[target] += dq
    assert tuple(y-x for x,y in zip(site_q(field),site_q(after_b)))==tuple(delta)
    undo_b,_ = scatter(after_b)
    undo_c,_ = transport(undo_b,p,nx,ny,True)
    assert undo_b==after_c and undo_c==field
    return after_b,1-p,currents,tags


def four_words(B,a,b):
    return (add(B,add(a,b)),add(neg(B),sub(a,b)),
            sub(B,add(a,b)),add(neg(B),sub(b,a)))


def prepare(B,a,b):
    field = [[Z]*4 for _ in range(8)]
    for y,word in enumerate(four_words(B,a,b)):
        field[y][2] = word
    return freeze(field)


def k_h(a,b,p=0):
    z = mul(a,conj(b))
    c = sub(ONE,conj(RHO)) if p==0 else sub(RHO,ONE)
    value = mul(z,c)
    return add(value,conj(value))


def audit_ring(B,a,b,p=0):
    initial = field = prepare(B,a,b)
    initial_p = p
    initial_accounts = accounts(field)
    expected_h = scale(4,add(h(B),add(h(a),h(b))))
    assert initial_accounts == (Z,Z,expected_h,4*(q(B)+q(a)+q(b)))
    total_h = {}
    total_q = {}
    least = None
    before_B,before_a,before_b = B,a,b
    for tick in range(1,11):
        old_p = p
        field,p,currents,tags = step(field,p,2,4)
        assert all(t==0 for t in tags)
        assert all(admit for *_,admit in currents)
        B = mul(RHO,B)
        if old_p == 0:
            b = mul(RHO,b)
        else:
            a = mul(RHO,a)
        assert field == prepare(B,a,b)
        assert accounts(field)==initial_accounts
        for source,target,rail,dh,dq,admit in currents:
            key = (source,target,rail)
            total_h[key] = add(total_h.get(key,Z),dh)
            total_q[key] = total_q.get(key,0)+dq
        if field==initial and p==initial_p and least is None:
            least = tick
    assert (field,p)==(initial,initial_p)
    assert least==(2 if all(v==Z for v in (before_B,before_a,before_b)) else 10)
    predicted_h = scale(5,k_h(before_a,before_b,initial_p))
    predicted_q = trace(predicted_h)//2
    for key in total_h:
        source,target,rail = key
        expected = predicted_h if rail==2 and source<4 else Z
        assert total_h[key]==expected
        assert total_q[key]==trace(expected)//2
    return {
        'Q':initial_accounts[3],
        'H':initial_accounts[2],
        'least_complete_period':least,
        'per_bond_H':predicted_h,
        'per_bond_Q':predicted_q,
    }


def audit_two_by_two():
    # Arbitrary material-zero fields: every unordered rail pair is fixed.
    # Test the universal proof on a deterministic nontrivial collection.
    words = [Z,ONE,JROOT,RHO,scale(2,ONE),J,sub(ONE,RHO)]
    checked = 0
    for a,b in product(words,repeat=2):
        field = [[Z]*4 for _ in range(4)]
        field[0][2],field[1][2],field[2][2],field[3][2] = a,b,neg(b),a
        field[0][3],field[1][3],field[2][3],field[3][3] = b,neg(a),a,b
        initial = field = freeze(field)
        p = 0
        sums = {}
        for _ in range(10):
            field,p,currents,tags = step(field,p,2,2)
            assert all(t==0 for t in tags)
            for source,target,rail,dh,dq,admit in currents:
                key = (source,target,rail)
                sums[key] = add(sums.get(key,Z),dh)
        assert (field,p)==(initial,0)
        assert all(v==Z for v in sums.values())
        checked += 1
    return checked


def main():
    assert mul(J,INVJ)==ONE and power(RHO,5)==ONE
    units = [scale(sign,power(RHO,k)) for sign in (-1,1) for k in range(5)]
    assert len(set(units))==10 and all(q(u)==2 for u in units)
    minimum_counts = Counter()
    full_minimum_counts = Counter()
    for pair in combinations(range(3),2):
        for u,v,p in product(units,units,(0,1)):
            args = [Z,Z,Z]
            args[pair[0]],args[pair[1]] = u,v
            r = audit_ring(*args,p)
            assert r['Q']==16 and r['H']==scale(8,ONE)
            full_minimum_counts[r['per_bond_Q']] += 1
            if args[0]==Z:
                minimum_counts[r['per_bond_Q']] += 1
    assert minimum_counts == {-25:40,0:120,25:40}
    assert full_minimum_counts == {-25:40,0:520,25:40}
    phase_table = [audit_ring(Z,ONE,power(RHO,k),0) for k in range(5)]
    assert [r['per_bond_Q'] for r in phase_table]==[25,0,0,0,-25]
    samples = [Z,ONE,JROOT,RHO,J,sub(ONE,RHO),scale(2,ONE)]
    for k in range(len(samples)):
        for p in (0,1):
            audit_ring(samples[k],samples[(k+1)%7],samples[(2*k+1)%7],p)
    # Three O basis modes, including the alternating rho^2 mode.
    for index in range(3):
        for basis in [power(JROOT,k) for k in range(4)]:
            args = [Z,Z,Z]
            args[index] = basis
            audit_ring(*args)
    count_2x2 = audit_two_by_two()
    print(json.dumps({
        'status':'NON-CANONICAL; exploratory exact native calculation',
        'carrier':'2x4 H3; 32 O-words plus matching bit; one four-site CLK column',
        'class':'zero column sum; all four CLK words congruent modulo 2; material zero',
        'resource_formula':'Q=4*(q(B)+q(a)+q(b))',
        'two_tick_map':'(B,a,b)->(rho^2*B,rho*a,rho*b)',
        'minimum_Q_with_nonzero_integrated_scalar_current_in_class':16,
        'minimum_phase_shell_cases_including_both_matching_bits':200,
        'minimum_phase_shell_current_counts':dict(sorted(minimum_counts.items())),
        'complete_Q16_shell_cases_including_both_matching_bits':600,
        'complete_Q16_shell_current_counts':dict(sorted(full_minimum_counts.items())),
        'phase_table_a_1_b_rho_k_initial_matching_0':phase_table,
        'two_by_two_material_zero_examples_audited':count_2x2,
        'native_bridge_to_Maxwell_all_six_fluxes':'not supplied; one ring current span has rational dimension at most two',
    },sort_keys=True,indent=2))
    print('EXACT NATIVE RING AUDIT PASS')


if __name__=='__main__':
    main()
