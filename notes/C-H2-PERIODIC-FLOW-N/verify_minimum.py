#!/usr/bin/env python3
"""NON-CANONICAL exact minima for the supplied h=2 cochain model.

Source of D2,D3: mathorn1973/twist-j PR #2346, immutable head
464e7af7142d40ced87e09fb61d5cb88d148f8a2,
probes/P-INTEGER-POINCARE-2/EXPECTED.txt (Apache-2.0 repository).
Independently written verification. Python standard library only.
This is a private exploratory computation, not a formal repository gate.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import lcm
import json

D = [
    [1,1,1,1,1,0,0,0,0,0],
    [0,0,1,0,1,1,1,1,0,0],
    [-1,-1,0,0,0,0,1,1,1,0],
    [0,-1,0,0,-1,-1,0,0,1,1],
    [1,0,0,1,0,-1,0,-1,0,1],
    [0,0,1,1,0,0,1,0,1,1],
]
D3 = [
    [-1,-1,0,0,0], [0,0,-1,-1,0], [1,0,1,0,0],
    [0,0,0,1,-1], [0,1,0,0,1], [-1,0,0,1,0],
    [0,-1,0,-1,0], [0,0,-1,0,-1], [-1,0,0,0,1],
    [0,1,-1,0,0],
]


def unit(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def trans(a):
    return [list(row) for row in zip(*a)]


def mul(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in trans(b)]
            for row in a]


def mv(a, x):
    return [sum(v*w for v,w in zip(row,x)) for row in a]


def rref(a):
    a = [list(map(Q, row)) for row in a]
    pivots = []
    for col in range(len(a[0])):
        pivot = next((i for i in range(len(pivots),len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        r = len(pivots)
        a[r],a[pivot] = a[pivot],a[r]
        v = a[r][col]
        a[r] = [x/v for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][col]:
                v = a[i][col]
                a[i] = [x-v*y for x,y in zip(a[i],a[r])]
        pivots.append(col)
        if len(pivots) == len(a):
            break
    return a,pivots


def inverse(a):
    n = len(a)
    b,pivots = rref([left+right for left,right in zip(a,unit(n))])
    assert pivots == list(range(n))
    return [row[n:] for row in b]


def nullspace(a):
    rr,pivots = rref(a)
    result = []
    for col in range(len(a[0])):
        if col in pivots:
            continue
        v = [Q(0)]*len(a[0])
        v[col] = Q(1)
        for row,pivot in enumerate(pivots):
            v[pivot] = -rr[row][col]
        scale = lcm(*(x.denominator for x in v))
        result.append([int(x*scale) for x in v])
    return result


I = unit(16)
A = [[0]*6+row for row in D]
A += [[-x for x in row]+[0]*10 for row in trans(D)]
left = [[I[i][j]-A[i][j] for j in range(16)] for i in range(16)]
right = [[I[i][j]+A[i][j] for j in range(16)] for i in range(16)]
T = mul(inverse(left),right)
powers = [I]
for _ in range(5):
    powers.append(mul(powers[-1],T))
assert powers[5] == I
assert mul(trans(T),T) == I
H = [[[int(4*x) for x in row] for row in p] for p in powers[1:5]]
assert all(Q(h,4) == x for hh,pp in zip(H,powers[1:5])
           for hr,pr in zip(hh,pp) for h,x in zip(hr,pr))
assert all(abs(x) == 1 for hh in H for row in hh for x in row)
assert mul(D,D3) == [[0]*5 for _ in range(6)]
constraints = [[0]*6+row for row in trans(D3)]
assert mul(constraints,T) == constraints


def constrained(x):
    return not any(mv(constraints,x))


def orbit(x):
    ys = [mv(h,x) for h in H]
    assert all(v % 4 == 0 for y in ys for v in y)
    return [list(x)]+[[v//4 for v in y] for y in ys]


def flux_twice(xs):
    """Returns 2 times the integrated flux, including step length h=2."""
    f = [[0]*10 for _ in range(6)]
    for x,y in zip(xs,xs[1:]+xs[:1]):
        sums = [a+b for a,b in zip(x,y)]
        for i in range(6):
            for j in range(10):
                f[i][j] += D[i][j]*sums[i]*sums[6+j]
    return f


def nonzero(a):
    return any(any(row) for row in a)


# Exact description of the entire invariant integer lattice:
# x mod 2 must lie in this binary kernel; one additional mod-4 row is enough.
h0 = H[0][0]
binary_rows = [sum((((a-b)//2) % 2) << j
                   for j,(a,b) in enumerate(zip(row,h0)))
               for hh in H for row in hh]
binary_rows.append((1<<16)-1)
code = [m for m in range(1<<16)
        if all((m & r).bit_count() % 2 == 0 for r in binary_rows)]
weight_enum = Counter(m.bit_count() for m in code)
assert dict(weight_enum) == {0:1,4:20,6:160,8:150,10:160,12:20,16:1}


def admitted(x):
    return sum(a*b for a,b in zip(h0,x)) % 4 == 0


def shell(squared_norm):
    # For squared_norm <= 8 every nonzero coordinate is +/-1 or +/-2.
    # A parity word determines the +/-1 locations, and each +/-2 costs 4.
    assert 0 < squared_norm <= 8
    result = []
    for mask in code:
        weight = mask.bit_count()
        rem = squared_norm-weight
        if rem < 0 or rem % 4:
            continue
        ones = [i for i in range(16) if mask >> i & 1]
        zeros = [i for i in range(16) if not(mask >> i & 1)]
        for twos in combinations(zeros,rem//4):
            positions = ones+list(twos)
            for signs in product((-1,1),repeat=len(positions)):
                x = [0]*16
                for i,sign in zip(positions,signs):
                    x[i] = sign if i in ones else 2*sign
                if admitted(x):
                    result.append(x)
    return result


counts = {}
full_counts = {}
minimum = []
for norm in range(1,9):
    states = shell(norm)
    retained = [x for x in states if constrained(x)]
    full_counts[norm] = len(states)
    counts[norm] = len(retained)
    if norm < 8:
        assert not retained
    else:
        minimum = retained
assert len(minimum) == 420

flow_count = Counter()
flow_classes = Counter()
supports = Counter()
for x in minimum:
    xs = orbit(x)
    assert all(constrained(y) and sum(v*v for v in y)==8 for y in xs)
    f = flux_twice(xs)
    key = nonzero(f)
    flow_count[key] += 1
    flow_classes[tuple(v for row in f for v in row)] += 1
    support = sum(any(y[i] for y in xs) for i in range(16))
    supports[(key,support)] += 1
    assert all(sum(row)==0 for row in f)
    assert all(sum(col)==0 for col in trans(f))
assert flow_count == {False:300,True:120}
assert len(flow_classes) == 13
assert supports == {(False,12):300,(True,15):120}
assert Counter(flow_classes.values()) == {10:12,300:1}
flow_basis = []
for i in range(6):
    pair = sorted(f for f in flow_classes if any(f) and not any(f[10*i:10*i+10]))
    assert len(pair)==2 and pair[0]==tuple(-v for v in pair[1])
    flow_basis.append(pair[1])
assert len(rref(trans(flow_basis))[1]) == 6
user = [2,0,0,0,0,0, 0,0,2,0,2,2,2,2,0,0]
user_flux = [v for row in flux_twice(orbit(user)) for v in row]
user_coefficients = [0,0,1,-1,1,-1]
assert user_flux == [sum(user_coefficients[k]*flow_basis[k][j] for k in range(6))
                     for j in range(60)]
assert user_flux[:10] == [2,-3,2,-3,2,0,0,0,0,0]
for x in minimum:
    f = flux_twice(orbit(x))
    assert flux_twice(orbit([-v for v in x])) == f
    assert flux_twice(orbit(x[:6]+[-v for v in x[6:]])) == [[-v for v in row] for row in f]

WITNESS = [-1,0,-1,0,1,-1, -1,0,0,-1,-1,1,0,0,0,0]
witness_orbit = orbit(WITNESS)
assert WITNESS in minimum and nonzero(flux_twice(witness_orbit))

# Minimum number of active original coordinates, at arbitrary energy.
# X parametrizes the constrained rational carrier as (e,D^T c).
X = [[int(i==j) for j in range(6)]+[0]*6 for i in range(6)]
X += [[0]*6+row for row in trans(D)]
assert len(rref(X)[1]) == 12
assert mul(constraints,X) == [[0]*12 for _ in range(5)]
sum_powers = [[sum(p[i][j] for p in powers[:5]) for j in range(16)]
              for i in range(16)]
assert mul(sum_powers,X) == [[0]*12 for _ in range(16)]
R = [[mul(p,X)[i] for p in powers[:4]] for i in range(16)]
assert all(len(rref(r)[1])==4 for r in R)
kernel_classes = {}
for i,j in combinations(range(16),2):
    rows = R[i]+R[j]
    basis = nullspace(rows)
    assert len(basis) == 4
    zero_set = tuple(k for k in range(16)
                     if all(not any(mv(R[k],v)) for v in basis))
    if zero_set in kernel_classes:
        continue
    # Clear all denominators in the orbit by multiplying each integral
    # initial field by four. Scaling preserves whether a quadratic form vanishes.
    fields = [[4*a for a in mv(X,v)] for v in basis]
    assert all(not nonzero(flux_twice(orbit(v))) for v in fields)
    assert all(not nonzero(flux_twice(orbit([a+b for a,b in zip(u,v)])))
               for u,v in combinations(fields,2))
    kernel_classes[zero_set] = fields
assert Counter(map(len,kernel_classes)) == {4:15,2:30}

# Every nonzero constrained rational orbit has rational cyclic dimension 4.
# The companion representation is integral, with no assertion of a native circuit.
W = trans(witness_orbit[:4])
U = [[0,0,0,-1],[1,0,0,-1],[0,1,0,-1],[0,0,1,-1]]
assert len(rref(W)[1]) == 4 and mul(T,W)==mul(W,U)
G = mul(trans(W),W)
assert G == [[8 if i==j else -2 for j in range(4)] for i in range(4)]
assert mul(mul(trans(U),G),U)==G

# Distinguish the unconstrained 16-coordinate carrier.
unconstrained = {}
for norm in (4,6):
    stats = Counter()
    for x in shell(norm):
        xs = orbit(x)
        stats[(xs[1]==xs[0],nonzero(flux_twice(xs)))] += 1
    unconstrained[norm] = {str(k):v for k,v in sorted(stats.items())}
assert unconstrained[4] == {'(False, False)':150,'(True, False)':10}
assert unconstrained[6] == {'(False, False)':1500,'(False, True)':3600,'(True, False)':20}

print(json.dumps({
    'status':'NON-CANONICAL; exploratory exact calculation, no native/physical claim',
    'invariant_lattice_binary_weight_enumerator':dict(sorted(weight_enum.items())),
    'constrained_shell_counts_by_squared_norm':counts,
    'minimum_energy':4,
    'minimum_states':420,
    'minimum_orbits':84,
    'minimum_nonzero_flux_states':120,
    'minimum_nonzero_flux_orbits':24,
    'minimum_distinct_fluxes_including_zero':len(flow_classes),
    'minimum_flux_basis_rank':6,
    'minimum_flux_basis_convention':'F_i: electric row i zero; flattened 2F lexicographically positive',
    'user_flux_coefficients_in_minimum_flux_basis':user_coefficients,
    'arbitrary_energy_minimum_active_original_coordinates_for_nonzero_flux':15,
    'two_zero_coordinate_pairs_checked':120,
    'two_zero_coordinate_kernel_classes':len(kernel_classes),
    'unconstrained_shell_statistics':unconstrained,
    'witness_orbit':witness_orbit,
    'witness_flux_times_two':flux_twice(witness_orbit),
    'four_coordinate_companion':U,
    'four_coordinate_energy_gram':G,
},sort_keys=True,indent=2))
print('EXACT MINIMUM AUDIT PASS')
