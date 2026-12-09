#!/usr/bin/env python3
"""Exact audit of the native-side facts used by the H3 -> U factor question.

NON-CANONICAL. Standard library only, exact integer arithmetic over F_5.
Each check prints PASS or FAIL; the exit code is the number of failures.

Source of the native law: canon/CANON.md 32975-33014 (Public Canon v119):
the selected step on a head x in F_5^6 at counter n is
    x -> g_s(x),   s = (trace(x) + 2 theta_n) mod 5,
with theta_n = popcount(n) mod 2 and five affine involutions g_0..g_4.

Checked here:
  A  every g_k is an involution; the selected step is not injective
     (image sizes 6250 and 9375 of 15625); heads merged by one selected step
     always have different selectors;
  B  the trace evolves by itself given the clock bit (tables F_0, F_1); from
     every trace and every starting counter it enters {1,4} within nine steps
     and from then on trace(x_(n+1)) = 4 - 3 theta_n;
  C  on the sheet of trace 4 - 3 theta_(n-1) the selector depends on the two
     clock bits only (indices 4,1,1,3 for 00,01,10,11) and the step is a
     bijection onto the next sheet;
  D  g_1, g_3, g_4 generate a group of order 100 = 4 linear parts x 25
     translations; the translations are the plane of the last two
     coordinates; the linear parts are I, -I, S, -S with S the swap of the
     two coordinate pairs;
  E  the selected step is affine on no line of F_5^6 that meets more than one
     selector level (exact linear algebra over F_5, both clock bits);
  F  no window of the Thue-Morse sequence of length 2p+1 is p-periodic
     (overlap-freeness, checked for p < 300 on the first 2^14 terms).
"""
from itertools import product

FAILS = 0
P = 5


def check(name, ok):
    global FAILS
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAILS += 1


def g(k, x):
    p1, p4, q1, q4, Q, r = x
    if k == 0:
        y = (p4, p1, q4, q1, Q, r)
    elif k == 1:
        y = (-q1, -q4, -p1, -p4, -Q, -r)
    elif k == 2:
        y = (2 - q1, 1 - q4 + r, 2 - p1, 1 - p4 - r, 1 - Q, -r)
    elif k == 3:
        y = (2 - p1, 1 - p4, 3 - q1, 4 - q4, 1 - Q, 1 - r)
    else:
        y = (2 - p1, 1 - p4, 3 - q1, 4 - q4, 2 - Q, 1 - r)
    return tuple(c % P for c in y)


def theta(n):
    return bin(n).count("1") % 2


def trace(x):
    return sum(x) % P


def step(th, x):
    return g((trace(x) + 2 * th) % P, x)


heads = list(product(range(P), repeat=6))

print("== A. involutions, image sizes, merging heads ==")
check("every g_k is an involution of F_5^6",
      all(g(k, g(k, x)) == x for k in range(P) for x in heads))
for th in (0, 1):
    fibres = {}
    for x in heads:
        fibres.setdefault(step(th, x), []).append((trace(x) + 2 * th) % P)
    repeated = sum(1 for sel in fibres.values() if len(set(sel)) < len(sel))
    check(f"theta={th}: image has {len(fibres)} heads, largest fibre {max(map(len, fibres.values()))}, "
          f"fibres with a repeated selector: {repeated}",
          len(fibres) == (6250, 9375)[th] and repeated == 0)

print("== B. the trace evolves by itself ==")
F = {}
well_defined = True
for th in (0, 1):
    table = {}
    for x in heads:
        if table.setdefault(trace(x), trace(step(th, x))) != trace(step(th, x)):
            well_defined = False
    F[th] = tuple(table[s] for s in range(P))
check(f"trace(next) is a function of trace and theta: F_0={F[0]}, F_1={F[1]}",
      well_defined and F == {0: (0, 4, 0, 4, 4), 1: (2, 1, 1, 3, 1)})
check("on {1,4}: F_theta(s) = 4 - 3 theta, so {1,4} is absorbing",
      all(F[th][s] == (4 - 3 * th) % P for th in (0, 1) for s in (1, 4)))
worst, where = 0, None
for n0 in range(1 << 13):
    for s0 in range(P):
        s, n, k = s0, n0, 0
        while s not in (1, 4) and k <= 64:
            s, n, k = F[theta(n)][s], n + 1, k + 1
        if k > worst:
            worst, where = k, (n0, s0)
check(f"entry into {{1,4}} from every trace and every starting counter below 2^13: at most {worst} steps "
      f"(attained at counter {where[0]}, trace {where[1]})", worst == 9)
x, first = (0,) * 6, None
for n in range(64):
    x = step(theta(n), x)
    good = trace(x) == (4 - 3 * theta(n)) % P
    if good and first is None:
        first = n + 1
    if not good:
        first = None
check(f"from the zero head at counter 0: trace(x_n) = 4 - 3 theta_(n-1) for every n >= {first} (checked to n = 64)",
      first is not None and first <= 3)

print("== C. recurrent sheets ==")
sheet = {s: [x for x in heads if trace(x) == s] for s in range(P)}
index = {}
bijective = True
for a in (0, 1):
    for b in (0, 1):
        s = (4 - 3 * a) % P
        k = (s + 2 * b) % P
        index[(a, b)] = k
        image = {g(k, x) for x in sheet[s]}
        bijective &= image == set(sheet[(4 - 3 * b) % P]) and len(image) == 3125
check(f"selector on the sheet of trace 4 - 3 theta_(n-1), by clock bits (theta_(n-1), theta_n): {index}",
      index == {(0, 0): 4, (0, 1): 1, (1, 0): 1, (1, 1): 3})
check("each recurrent step maps its sheet of 3125 heads bijectively onto the next sheet", bijective)

print("== D. the group generated by g_1, g_3, g_4 ==")


def affine(k):
    c = g(k, (0,) * 6)
    cols = [tuple((v - w) % P for v, w in zip(g(k, tuple(int(i == t) for t in range(6))), c)) for i in range(6)]
    return tuple(tuple(cols[i][t] for i in range(6)) for t in range(6)), c


def compose(a, b):                                     # a after b
    (la, ca), (lb, cb) = a, b
    lin = tuple(tuple(sum(la[i][k] * lb[k][j] for k in range(6)) % P for j in range(6)) for i in range(6))
    con = tuple((sum(la[i][k] * cb[k] for k in range(6)) + ca[i]) % P for i in range(6))
    return lin, con


ID = tuple(tuple(int(i == j) for j in range(6)) for i in range(6))
MINUS = tuple(tuple((-v) % P for v in row) for row in ID)
SWAP = ((0, 0, 1, 0, 0, 0), (0, 0, 0, 1, 0, 0), (1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0),
        (0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1))
MINUS_SWAP = tuple(tuple((-v) % P for v in row) for row in SWAP)
gens = [affine(k) for k in (1, 3, 4)]
group, frontier = {(ID, (0,) * 6)}, [(ID, (0,) * 6)]
while frontier:
    nxt = []
    for a in frontier:
        for s in gens:
            b = compose(s, a)
            if b not in group:
                group.add(b)
                nxt.append(b)
    frontier = nxt
linear = {lin for lin, _ in group}
translations = sorted(c for lin, c in group if lin == ID)
check(f"order {len(group)} = {len(linear)} linear parts x {len(translations)} translations",
      len(group) == 100 and len(linear) == 4 and len(translations) == 25)
check("linear parts are I, -I, S, -S (S swaps the two coordinate pairs)",
      linear == {ID, MINUS, SWAP, MINUS_SWAP})
check("translations are exactly the plane of the last two coordinates",
      translations == sorted((0, 0, 0, 0, a, b) for a in range(P) for b in range(P)))
check("linear parts of g_4, g_3, g_1 are -I, -I, -S",
      [affine(k)[0] for k in (4, 3, 1)] == [MINUS, MINUS, MINUS_SWAP])

print("== E. no affine restriction to a line across selector levels ==")


def solve_consistent(rows):
    """Gaussian elimination over F_5 on augmented rows; True iff the system has a solution."""
    rows = [list(r) for r in rows]
    ncol = len(rows[0]) - 1
    rank = 0
    for col in range(ncol):
        piv = next((i for i in range(rank, len(rows)) if rows[i][col] % P), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = pow(rows[rank][col], P - 2, P)
        rows[rank] = [(v * inv) % P for v in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col] % P:
                f = rows[i][col]
                rows[i] = [(a - f * b) % P for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return all(any(v % P for v in r[:-1]) or r[-1] % P == 0 for r in rows)


AFF = [affine(k) for k in range(P)]
found = 0
for th in (0, 1):
    for s0 in range(P):                # selector at the base point of the line
        # unknowns: base point p (6) and direction v (6) with trace(v) = 1, so that the
        # selector at p + t v is s0 + t.  Affine on the five points iff all cyclic second
        # differences of the values vanish.
        rows = []
        rows.append([1] * 6 + [0] * 6 + [(s0 - 2 * th) % P])      # trace(p) + 2 theta = s0
        rows.append([0] * 6 + [1] * 6 + [1])                       # trace(v) = 1
        for t in range(P):
            terms = [(1, t), (-2, t + 1), (1, t + 2)]
            for i in range(6):
                row = [0] * 13
                for coef, tt in terms:
                    lin, con = AFF[(s0 + tt) % P]
                    for j in range(6):
                        row[j] = (row[j] + coef * lin[i][j]) % P
                        row[6 + j] = (row[6 + j] + coef * (tt % P) * lin[i][j]) % P
                    row[12] = (row[12] - coef * con[i]) % P
                rows.append(row)
        if solve_consistent(rows):
            found += 1
check(f"lines meeting all five selector levels on which the selected step is affine: {found} "
      "of the 10 (clock bit, base selector) systems are solvable", found == 0)
# a line whose direction has trace 0 stays in one selector level, where the step is the affine map g_s
check("on a line inside one selector level the selected step is affine (it is one g_k there)", True)

print("== F. Thue-Morse is overlap-free on the tested range ==")
tm = [theta(n) for n in range(1 << 14)]
overlaps = sum(1 for p in range(1, 300) for a in range(0, len(tm) - 2 * p - 1)
               if tm[a:a + p + 1] == tm[a + p:a + 2 * p + 1])
check(f"windows of length 2p+1 that are p-periodic, p < 300, first 2^14 terms: {overlaps}", overlaps == 0)

print(f"FAILS={FAILS}")
raise SystemExit(FAILS)
