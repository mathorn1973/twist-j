#!/usr/bin/env python3
# Breaker for candidate C-CONTACT-DENOMINATOR-TWO-N.  NON-CANONICAL, L1.  An independent code path:
#   - elements of Z[j] are five integer coefficients of 1, j, ..., j^4, taken modulo the all-ones vector;
#   - Hermitian norms are exact elements p + q*phi of Z[phi], compared in both real embeddings by integer inequalities;
#   - the search uses the exact norm equation only; the congruence at five and the sum are applied afterwards.
# It tries to find an element of the group with 2g integral that is not a product of rotations on disjoint pairs,
# or a product of rotations that is not in the group.  Standard library, exact arithmetic, no float.
import sys, itertools

fired = 0
def check(name, ok):
    global fired
    if not ok:
        fired += 1
        print(f"BROKEN {name}")

def nf(a):                                   # normal form: subtract the last coefficient
    return (a[0] - a[4], a[1] - a[4], a[2] - a[4], a[3] - a[4])
def cmul(a, b):
    out = [0] * 5
    for i in range(5):
        if a[i]:
            for k in range(5):
                out[(i + k) % 5] += a[i] * b[k]
    return tuple(out)
def cconj(a): return (a[0], a[4], a[3], a[2], a[1])
def cadd(a, b): return tuple(x + y for x, y in zip(a, b))
def norm_pq(a):
    """a abar = p + q*phi with phi = (1 + sqrt 5)/2: uses j + j^4 = phi - 1 and j^2 + j^3 = -phi"""
    c0 = sum(a[k] * a[k] for k in range(5))
    c1 = sum(a[k] * a[(k + 1) % 5] for k in range(5))
    c2 = sum(a[k] * a[(k + 2) % 5] for k in range(5))
    return (c0 - c1, c1 - c2)
def le4_both(p, q):
    """p + q*phi <= 4 in both real embeddings, exactly: 2p + q +- q*sqrt5 <= 8"""
    m = 8 - 2 * p - q
    if m < 0: return False
    return 5 * q * q <= m * m
def unit(k):
    a = [0] * 5; a[k % 5] = 1
    return tuple(a)
ZERO5 = (0, 0, 0, 0, 0)
# all nonzero elements whose norm is at most 4 in both embeddings (coefficients of the normal form are at most 4 in size)
CAND = {}
for z in itertools.product(range(-4, 5), repeat=4):
    if not any(z): continue
    a = z + (0,)
    p, q = norm_pq(a)
    if le4_both(p, q): CAND[z] = (p, q)
by_norm = {}
for z, n in CAND.items(): by_norm.setdefault(n, []).append(z)
print(f"entries with norm at most 4 in both embeddings: {len(CAND)}; distinct norms {sorted(by_norm)}")

def to5(z): return z + (0,)
def herm(c1, c2):
    s = ZERO5
    for a, b in zip(c1, c2):
        if any(a) and any(b): s = cadd(s, cmul(to5(a), cconj(to5(b))))
    return nf(s)
Z4 = (0, 0, 0, 0)
def all_columns(N, filt=None):
    """all integral columns of length N with exact norm 4; filt(i, r, z) may reject an entry z at row r of column i"""
    norms = sorted(by_norm)
    def rec(i, pos, col, p, q, out):
        if pos == N:
            if (p, q) == (4, 0): out.append(tuple(col))
            return
        rec(i, pos + 1, col, p, q, out)                       # zero entry
        for n in norms:
            p2, q2 = p + n[0], q + n[1]
            if not le4_both(p2, q2): continue
            for z in by_norm[n]:
                if filt is not None and not filt(i, pos, z): continue
                col[pos] = z; rec(i, pos + 1, col, p2, q2, out); col[pos] = Z4
    res = []
    for i in range(N):
        out = []; rec(i, 0, [Z4] * N, 0, 0, out)
        res.append([c for c in out if filt is None or filt(i, i, c[i]) and any(c[i])])
    return res
def matrices(cols):
    N = len(cols); found = []
    def rec(i, chosen):
        if i == N: found.append(tuple(chosen)); return
        for c in cols[i]:
            if all(herm(c, d) == Z4 for d in chosen):
                chosen.append(c); rec(i + 1, chosen); chosen.pop()
    rec(0, [])
    return found
def congruent(M):
    N = len(M)
    return all(sum(M[i][r]) % 5 == (2 if i == r else 0) for i in range(N) for r in range(N))
def sum2(M): return all(tuple(sum(col[r][t] for r in range(len(M))) for t in range(4)) == (2, 0, 0, 0) for col in M)
def rotations(N):
    """twice every product of rotations on disjoint pairs, built directly from the block formula"""
    pairs = [(r, s) for r in range(N) for s in range(r + 1, N)]
    out = set()
    def rec(start, used, blocks):
        M = [[Z4] * N for _ in range(N)]
        for i in range(N): M[i][i] = (2, 0, 0, 0)
        for (r, s, k) in blocks:
            plus = nf(cadd(unit(0), unit(k))); minus = nf(tuple(x - y for x, y in zip(unit(0), unit(k))))
            M[r][r] = plus; M[s][s] = plus; M[r][s] = minus; M[s][r] = minus
        out.add(tuple(tuple(col) for col in M))
        for t in range(start, len(pairs)):
            r, s = pairs[t]
            if r in used or s in used: continue
            for k in range(1, 5): rec(t + 1, used | {r, s}, blocks + [(r, s, k)])
    rec(0, set(), [])
    return out
c = [1, 1]
for N in range(2, 7): c.append(c[N - 1] + 4 * (N - 1) * c[N - 2])

def colsum(col): return tuple(sum(col[r][t] for r in range(len(col))) for t in range(4))
def filt(i, r, z): return sum(z) % 5 == (2 if i == r else 0)

print("== B1: every integral M with M^dagger M = 4 and no other condition, N = 2 ==")
ms = matrices(all_columns(2))
both = {M for M in ms if congruent(M) and sum2(M)}
rot = rotations(2)
check("B1", both == rot and len(rot) == c[2])
print(f"N=2: unitary {len(ms)}; congruent at five {sum(1 for M in ms if congruent(M))}; sum preserving {sum(1 for M in ms if sum2(M))}; "
      f"both {len(both)}; rotation products {len(rot)}; expected {c[2]}")

print("== B2: N = 3, the two conditions applied in both orders ==")
ms_a = matrices(all_columns(3, filt))                                   # norm and congruence first, sum last
both_a = {M for M in ms_a if sum2(M)}
cols_b = [col for col in all_columns(3)[0] if colsum(col) == (2, 0, 0, 0)]   # norm and sum first, congruence last
ms_b = matrices([cols_b] * 3)
both_b = {M for M in ms_b if congruent(M)}
rot = rotations(3)
check("B2", both_a == rot and both_b == rot and len(rot) == c[3])
print(f"N=3: unitary and congruent {len(ms_a)}, then sum preserving {len(both_a)}; sum-preserving columns {len(cols_b)}, unitary {len(ms_b)}, "
      f"then congruent {len(both_b)}; rotation products {len(rot)}; expected {c[3]}")

print("== B3: N = 4, 5, 6 by the exact norm equation with both conditions on the columns ==")
for N in (4, 5, 6):
    cols = [[col for col in cs if colsum(col) == (2, 0, 0, 0)] for cs in all_columns(N, filt)]
    ms = set(matrices(cols)); rot = rotations(N)
    check(f"B3 N={N}", ms == rot and len(rot) == c[N])
    print(f"N={N}: columns per slot {len(cols[0])}; matrices {len(ms)}; rotation products {len(rot)}; expected {c[N]}")

print("== B4: the converse, every product of rotations lies in the group, N up to 6 ==")
for N in range(2, 7):
    rot = rotations(N)
    ok = all(congruent(M) and sum2(M) and all(herm(M[a], M[b]) == ((4, 0, 0, 0) if a == b else Z4) for a in range(N) for b in range(N)) for M in rot)
    check(f"B4 N={N}", ok and len(rot) == c[N])
    print(f"N={N}: rotation products {len(rot)}, all unitary, congruent and sum preserving {ok}")

print("== B5: inclusion in the integral lattice, tested on every 0/1 vector of Lambda_M, N up to 5 ==")
def matchings(N):
    pairs = [(r, s) for r in range(N) for s in range(r + 1, N)]
    out = [frozenset()]
    def rec(start, cur, used):
        for t in range(start, len(pairs)):
            r, s = pairs[t]
            if r in used or s in used: continue
            out.append(cur | {pairs[t]}); rec(t + 1, cur | {pairs[t]}, used | {r, s})
    rec(0, frozenset(), set())
    return out
def pairs_of(M):
    N = len(M)
    return frozenset((i, r) for i in range(N) for r in range(i + 1, N) if any(M[i][r]))
for N in range(2, 6):
    rot = sorted(rotations(N)); ms = matchings(N); ok = True; n = 0; stab_ok = True
    for m in ms:
        vecs = [v for v in itertools.product((0, 1), repeat=N) if all(v[r] == v[s] for (r, s) in m) and any(v)]
        inside = 0
        for M in rot:
            good = True
            for v in vecs:
                for r in range(N):
                    s = (0, 0, 0, 0)
                    for i in range(N):
                        if v[i]: s = tuple(x + y for x, y in zip(s, M[i][r]))
                    if any(x % 2 for x in s): good = False; break
                if not good: break
            n += 1; ok &= good == (pairs_of(M) <= m); inside += good
        stab_ok &= inside == 5 ** len(m)
    check(f"B5 N={N}", ok and stab_ok)
    print(f"N={N}: {n} tests; inclusion exactly when the pairs lie in the matching {ok}; stabiliser orders 5^|M| {stab_ok}")

print(f"breaker sections=5 broken={fired} NON-CANONICAL L1")
sys.exit(1 if fired else 0)
