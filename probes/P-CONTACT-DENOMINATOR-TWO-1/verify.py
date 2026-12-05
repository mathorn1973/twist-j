#!/usr/bin/env python3
# Verifier for candidate C-CONTACT-DENOMINATOR-TWO-N.  NON-CANONICAL, L1.
# Python standard library only, exact integer arithmetic, no float.
# O = Z[j], j a primitive fifth root of unity; an element is its four integer coefficients in (1, j, j^2, j^3).
import sys, itertools

fired = 0
def check(section, ok):
    global fired
    if not ok:
        fired += 1
        print(f"FIRED {section}")

def add(x, y): return (x[0] + y[0], x[1] + y[1], x[2] + y[2], x[3] + y[3])
def sub(x, y): return (x[0] - y[0], x[1] - y[1], x[2] - y[2], x[3] - y[3])
def scal(k, x): return (k * x[0], k * x[1], k * x[2], k * x[3])
def mul(x, y):
    c = [0] * 7
    for i in range(4):
        for k in range(4):
            c[i + k] += x[i] * y[k]
    c[0] += c[5]; c[1] += c[6]
    return (c[0] - c[4], c[1] - c[4], c[2] - c[4], c[3] - c[4])
def conj(x):
    c0, c1, c2, c3 = x
    return (c0 - c1, -c1, c3 - c1, c2 - c1)
def trace(x): return 4 * x[0] - x[1] - x[2] - x[3]
def residue5(x): return sum(x) % 5                    # reduction modulo (1 - j)
def even(x): return all(c % 2 == 0 for c in x)
ZERO, ONE, TWO, FOUR = (0, 0, 0, 0), (1, 0, 0, 0), (2, 0, 0, 0), (4, 0, 0, 0)
JP = [ONE]
for _ in range(4): JP.append(mul(JP[-1], (0, 1, 0, 0)))
assert mul(JP[4], JP[1]) == ONE and add(add(add(add(JP[0], JP[1]), JP[2]), JP[3]), JP[4]) == ZERO

# ---------------------------------------------------------------- section 1: the trace form
BOX = range(-4, 5)
ELS = [(a, b, c, d) for a in BOX for b in BOX for c in BOX for d in BOX]
Q = {}
ok = True
for z in ELS:
    q = 5 * sum(c * c for c in z) - sum(z) ** 2
    ok &= trace(mul(z, conj(z))) == q
    Q[z] = q
check("trace form", ok)
print(f"section 1 trace form: Tr(z zbar) = 5 sum a^2 - (sum a)^2 on {len(ELS)} elements")

# ---------------------------------------------------------------- section 2: short elements
SHORT = [z for z in ELS if Q[z] <= 16]               # complete: Q >= max a_r^2, so every such z lies in the box
diag = [z for z in SHORT if residue5(z) == 2]
off = [z for z in SHORT if residue5(z) == 0 and z != ZERO]
diag_traces = sorted(set(Q[z] for z in diag)); off_min = min(Q[z] for z in off)
want_diag = {add(JP[a], JP[b]) for a in range(5) for b in range(a + 1, 5)}
want_off = {sub(JP[a], JP[b]) for a in range(5) for b in range(5) if a != b}
check("short diagonal", diag_traces == [6, 16] and {z for z in diag if Q[z] == 6} == want_diag and len(want_diag) == 10)
check("short off-diagonal", off_min == 10 and {z for z in off if Q[z] == 10} == want_off and len(want_off) == 20)
t16 = [z for z in diag if Q[z] == 16]
t16_norm4 = [z for z in t16 if mul(z, conj(z)) == FOUR]
catch = (1, 1, 1, -1)
check("trace sixteen", sorted(t16_norm4) == sorted(scal(2, JP[k]) for k in range(5)) and catch in t16 and mul(catch, conj(catch)) != FOUR)
print(f"section 2 short elements: residue 2 traces {diag_traces}, minimal {len(want_diag)}; residue 0 minimal trace {off_min}, minimal {len(want_off)}; "
      f"residue 2 trace 16: {len(t16)} elements, exact norm 4: {len(t16_norm4)}")

# ---------------------------------------------------------------- sections 3 and 4: columns and matrices
NORM = {z: mul(z, conj(z)) for z in SHORT}
def columns(N, i):
    """all integral columns with exact Hermitian norm 4, diagonal residue 2, other residues 0, sum 2"""
    out = []; others = [r for r in range(N) if r != i]
    for zd in diag:
        budget = 16 - Q[zd]
        def rec(pos, col, used):
            if pos == len(others):
                if used != budget: return
                n, s = ZERO, ZERO
                for z in col:
                    if z != ZERO: n = add(n, NORM[z]); s = add(s, z)
                if n == FOUR and s == TWO: out.append(tuple(col))
                return
            rec(pos + 1, col, used)
            for z in off:
                if used + Q[z] <= budget:
                    col[others[pos]] = z; rec(pos + 1, col, used + Q[z]); col[others[pos]] = ZERO
        col = [ZERO] * N; col[i] = zd
        rec(0, col, 0)
    return out
def herm(c1, c2):
    s = ZERO
    for a, b in zip(c1, c2):
        if a != ZERO and b != ZERO: s = add(s, mul(a, conj(b)))
    return s
def census(N):
    cols = [columns(N, i) for i in range(N)]
    found = []
    def rec(i, chosen):
        if i == N: found.append(tuple(chosen)); return
        for c in cols[i]:
            if all(herm(c, d) == ZERO for d in chosen):
                chosen.append(c); rec(i + 1, chosen); chosen.pop()
    rec(0, [])
    return cols, found
def expected_columns(N, i):
    out = {tuple(TWO if r == i else ZERO for r in range(N))}
    for r in range(N):
        if r == i: continue
        for k in range(1, 5):
            col = [ZERO] * N; col[i] = add(ONE, JP[k]); col[r] = sub(ONE, JP[k]); out.add(tuple(col))
    return out
def support(M):
    """the pairs of a block matrix of rotations, or None if M is not of that shape"""
    N = len(M); pairs = set()
    for i in range(N):
        col = M[i]; nz = [r for r in range(N) if col[r] != ZERO]
        if nz == [i]:
            if col[i] != TWO: return None
            continue
        if len(nz) != 2 or i not in nz: return None
        r = nz[0] if nz[1] == i else nz[1]
        ks = [k for k in range(1, 5) if col[i] == add(ONE, JP[k]) and col[r] == sub(ONE, JP[k])]
        if len(ks) != 1 or M[r][i] != col[r] or M[r][r] != col[i]: return None
        pairs.add((min(i, r), max(i, r)))
    return frozenset(pairs)
c = [1, 1]
for N in range(2, 8): c.append(c[N - 1] + 4 * (N - 1) * c[N - 2])
def fact(n): return 1 if n < 2 else n * fact(n - 1)
closed = [sum(fact(N) // (fact(N - 2 * m) * 2 ** m * fact(m)) * 4 ** m for m in range(N // 2 + 1)) for N in range(8)]
check("count formulas agree", c == closed)
FOUND = {}
for N in range(2, 8):
    cols, found = census(N)
    check(f"columns N={N}", all(set(cols[i]) == expected_columns(N, i) and len(cols[i]) == 1 + 4 * (N - 1) for i in range(N)))
    sup = [support(M) for M in found]
    rows_ok = all(all(add_all == TWO for add_all in [tuple(sum(M[i][r][t] for i in range(N)) for t in range(4)) for r in range(N)]) for M in found)
    check(f"matrices N={N}", len(found) == c[N] and len(set(found)) == c[N] and None not in sup and rows_ok)
    FOUND[N] = list(zip(found, sup))
    print(f"section 3-4 N={N}: columns per slot {len(cols[0])}, matrices {len(found)}, expected {c[N]}, all block rotations {None not in sup}")

# ---------------------------------------------------------------- section 5: inclusion, stabilisers, transporters
def matchings(N):
    pairs = [(r, s) for r in range(N) for s in range(r + 1, N)]
    out = [frozenset()]
    def rec(start, cur, used):
        for t in range(start, len(pairs)):
            r, s = pairs[t]
            if r in used or s in used: continue
            nxt = cur | {pairs[t]}
            out.append(nxt); rec(t + 1, nxt, used | {r, s})
    rec(0, frozenset(), set())
    return out
def basis(N, m):
    used = {i for p in m for i in p}; out = []
    for (r, s) in m:
        for sg in (1, -1):
            b = [0] * N; b[r] = 1; b[s] = sg; out.append(b)
    for i in range(N):
        if i not in used:
            b = [0] * N; b[i] = 1; out.append(b)
    return out
def image2(M, b):
    """M b, where M = 2g is stored by columns; g b is integral exactly when every entry is even"""
    N = len(M); out = [ZERO] * N
    for i in range(N):
        if b[i]:
            col = M[i]
            for r in range(N):
                if col[r] != ZERO: out[r] = add(out[r], scal(b[i], col[r]))
    return out
for N in range(2, 7):
    ms = matchings(N); n_tests = 0; ok_incl = True; ok_stab = True; transporters = 0
    bases = {m: basis(N, m) for m in ms}
    for m in ms:
        inside = 0
        for M, sup in FOUND[N]:
            incl = all(all(even(x) for x in image2(M, b)) for b in bases[m]); n_tests += 1
            ok_incl &= incl == (sup <= m)
            if incl:
                inside += 1
                for m2 in ms:
                    if m2 != m and len(m2) == len(m):
                        # g Lambda_m inside Lambda_m2: the image is integral and satisfies the congruences of m2
                        if all(all(c4 % 4 == 0 for c4 in sub(v[r], v[s])) for b in bases[m] for v in [image2(M, b)] for (r, s) in m2):
                            transporters += 1
        ok_stab &= inside == 5 ** len(m)
    check(f"inclusion N={N}", ok_incl); check(f"stabilisers N={N}", ok_stab); check(f"transporters N={N}", transporters == 0)
    print(f"section 5 N={N}: matchings {len(ms)}, inclusion tests {n_tests}, inclusion equals support-in-matching {ok_incl}, "
          f"stabiliser orders 5^|M| {ok_stab}, transporters between different matchings {transporters}")

# ---------------------------------------------------------------- section 6: controls
def unitary4(M):
    N = len(M)
    return all(herm(M[a], M[b]) == (FOUR if a == b else ZERO) for a in range(N) for b in range(N))
def congruent(M):
    N = len(M)
    return all(residue5(M[i][r]) == (2 if i == r else 0) for i in range(N) for r in range(N))
def colsum2(M): return all(tuple(sum(col[r][t] for r in range(len(M))) for t in range(4)) == TWO for col in M)
phase = ((scal(2, JP[1]), ZERO, ZERO), (ZERO, TWO, ZERO), (ZERO, ZERO, TWO))                # twice diag(j, 1, 1)
swap = ((ZERO, TWO, ZERO), (TWO, ZERO, ZERO), (ZERO, ZERO, TWO))                             # twice the transposition (1 2)
listed3 = {M for M, sup in FOUND[3]}
check("control phase", unitary4(phase) and congruent(phase) and not colsum2(phase) and phase not in listed3)
check("control swap", unitary4(swap) and colsum2(swap) and not congruent(swap) and swap not in listed3)
check("listed are in the group", all(unitary4(M) and congruent(M) and colsum2(M) for N in range(2, 7) for M, sup in FOUND[N]))
print("section 6 controls: phase on one slot fails only the sum; transposition fails only the congruence; neither is listed")
print(f"completed sections=6 fired={fired} NON-CANONICAL L1")
sys.exit(1 if fired else 0)
