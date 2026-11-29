#!/usr/bin/env python3
# RECON, NON-CANONICAL. Five slots, chain A = 12, B = 23, C = 34, D = 45; tori T1 = <A,C>, T2 = <B,D>.
# An alternating block word is x_1 y_1 x_2 ... with nontrivial x in T1 and y in T2 (first applied first), m blocks.
# A block is full when both exponents are nonzero and half otherwise.  Statements under attack, fixed before the first run:
#   W1  The term at 2^-m survives exactly when K = D_m L' D_(m-1) ... L' D_1 over F_16 is nonzero (L = [[1,0],[1,1]], L' alternates
#       L and its transpose), and this is decided by one direction z in P^1(F_16): full T1 block z -> (t_C/t_A)(1+z), full T2 block
#       z -> (t_D/t_B) z/(1+z); a half block resets z to an axis and kills when z is  A: infinity, C: 1, B: 1, D: 0.
#       Tested against the exact denominator: d_1 = m exactly when the automaton survives.  Falsifier: one word where they differ.
#   W2  A cyclically alternating word with at most one cancelling pair of consecutive half blocks has a rotation whose denominator
#       is exactly 2^m, so it is not the identity.  Falsifier: such a word whose chosen rotation has a smaller denominator.
#   W3  Census of cancelling segments (half, r full blocks, half) for r = 0..3.
#   W4  For N = 2s+1 slots the matrix between the two parity frames is unimodular and 4 P1 P2 P1 has characteristic polynomial
#       q_N(y) with p_(2s)(x) = q_N(x^2), p_n = x p_(n-1) - p_(n-2) (roots 4 cos^2(k pi / N), k = 1..s).
#   Data only: how far the exact denominator falls below m against the number of cancelling pairs.
# Exact arithmetic only, standard library only.
import sys, random, itertools
from fractions import Fraction

FAILS = 0
def gate(name, ok, info=""):
    global FAILS
    if not ok: FAILS += 1
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {info}", flush=True)

def add(x, y): return (x[0] + y[0], x[1] + y[1], x[2] + y[2], x[3] + y[3])
def sub(x, y): return (x[0] - y[0], x[1] - y[1], x[2] - y[2], x[3] - y[3])
def scal(k, x): return (k * x[0], k * x[1], k * x[2], k * x[3])
def mul(x, y):
    c = [0] * 7
    for i in range(4):
        xi = x[i]
        if xi:
            c[i] += xi * y[0]; c[i + 1] += xi * y[1]; c[i + 2] += xi * y[2]; c[i + 3] += xi * y[3]
    c[0] += c[5]; c[1] += c[6]
    c4 = c[4]
    return (c[0] - c4, c[1] - c4, c[2] - c4, c[3] - c4)
ZERO, ONE, RHO = (0, 0, 0, 0), (1, 0, 0, 0), (0, 0, 1, 0)
RP = [ONE]
for _ in range(4): RP.append(mul(RP[-1], RHO))
def is_even(x): return not (x[0] & 1 or x[1] & 1 or x[2] & 1 or x[3] & 1)
def half(x): return (x[0] >> 1, x[1] >> 1, x[2] >> 1, x[3] >> 1)
PQ = [None] + [(add(ONE, RP[e]), sub(ONE, RP[e])) for e in range(1, 5)]
IDENT = (0, tuple(tuple(ONE if r == c else ZERO for c in range(5)) for r in range(5)))
def lmulc(g, v, e):
    k, M = g; r, s = v, v + 1
    P, Q = PQ[e]
    rr, rs = M[r], M[s]
    nr = tuple(add(mul(P, a), mul(Q, b)) for a, b in zip(rr, rs))
    ns = tuple(add(mul(Q, a), mul(P, b)) for a, b in zip(rr, rs))
    rows = list(M)
    if all(is_even(x) for x in nr) and all(is_even(x) for x in ns):
        rows[r] = tuple(half(x) for x in nr); rows[s] = tuple(half(x) for x in ns)
    else:
        k += 1
        rows[r] = nr; rows[s] = ns
        for i in range(5):
            if i != r and i != s: rows[i] = tuple(scal(2, x) for x in rows[i])
    M = tuple(rows)
    while k > 0 and all(is_even(x) for row in M for x in row):
        M = tuple(tuple(half(x) for x in row) for row in M); k -= 1
    return (k, M)
A_, B_, C_, D_ = 0, 1, 2, 3
LET = ((A_, C_), (B_, D_))
def apply_block(g, side, e1, e2):
    if e1: g = lmulc(g, LET[side][0], e1)
    if e2: g = lmulc(g, LET[side][1], e2)
    return g
def exact_depth(word):
    g = IDENT
    for (side, e1, e2) in word: g = apply_block(g, side, e1, e2)
    return g[0]

# F_16 = O / 2O
def enc(x): return (x[0] & 1) | ((x[1] & 1) << 1) | ((x[2] & 1) << 2) | ((x[3] & 1) << 3)
def dec(n): return (n & 1, (n >> 1) & 1, (n >> 2) & 1, (n >> 3) & 1)
MT = [[enc(mul(dec(a), dec(b))) for b in range(16)] for a in range(16)]
INV = [0] * 16
for a in range(1, 16):
    for b in range(1, 16):
        if MT[a][b] == 1: INV[a] = b
T = [0] + [enc(sub(RP[e], ONE)) for e in range(1, 5)]            # t_e = rho^e - 1 modulo 2, t_0 = 0
INF = "inf"
def top_matrix(word):
    """K = D_m L' ... L' D_1 over F_16 as a 2x2 matrix; rows in the frame of the last block"""
    K = None
    for (side, e1, e2) in word:
        d1, d2 = T[e1], T[e2]
        if K is None:
            K = [[d1, 0], [0, d2]]
        else:
            if side == 0: rows = [K[0], [K[0][0] ^ K[1][0], K[0][1] ^ K[1][1]]]            # L   = [[1,0],[1,1]]
            else:         rows = [[K[0][0] ^ K[1][0], K[0][1] ^ K[1][1]], K[1]]            # L^T = [[1,1],[0,1]]
            K = [[MT[d1][x] for x in rows[0]], [MT[d2][x] for x in rows[1]]]
    return K
def alive_matrix(word): return any(x for row in top_matrix(word) for x in row)
def step_dir(z, side, e1, e2):
    """one block on the direction z of the left vector; returns the new direction or None when the top term dies"""
    if e1 and e2:
        k = MT[T[e2]][INV[T[e1]]]
        if side == 0:                                    # z -> k (1 + z)
            return INF if z == INF else MT[k][1 ^ z]
        if z == INF: return k                            # z -> k z / (1 + z)
        if z == 1: return INF
        return MT[k][MT[z][INV[1 ^ z]]]
    first = bool(e1)                                     # half block on the first letter of the torus (A or B), else on C or D
    if side == 0: dead = (z == INF) if first else (z == 1)
    else:         dead = (z == 1) if first else (z == 0)
    if dead: return None
    return 0 if first else INF
def alive_direction(word):
    z = None; started = False
    for (side, e1, e2) in word:
        if not started:
            if e1 and e2: continue                       # rank two so far
            started = True; z = 0 if e1 else INF
        else:
            z = step_dir(z, side, e1, e2)
            if z is None: return False
    return True

BLOCKS = [(a, c) for a in range(5) for c in range(5) if a or c]
FULL = [(a, c) for (a, c) in BLOCKS if a and c]
HALF = [(a, c) for (a, c) in BLOCKS if not (a and c)]

print("== part W1: the automaton against the exact denominator ==")
ok = True; n = 0; dead = 0
def rec(g, word, side, maxm):
    global ok, n, dead
    for (e1, e2) in BLOCKS:
        h = apply_block(g, side, e1, e2); w = word + [(side, e1, e2)]; n += 1
        am, ad = alive_matrix(w), alive_direction(w)
        ok &= am == ad and (h[0] == len(w)) == am and h[0] <= len(w)
        dead += not am
        if len(w) < maxm: rec(h, w, 1 - side, maxm)
rec(IDENT, [], 0, 3); rec(IDENT, [], 1, 3)
gate("W1 all alternating block words up to three blocks: matrix, direction automaton and exact denominator agree", ok, f"{n} words, top term dead in {dead}")
rng = random.Random(2026112916)
def random_word(m, p_half, p_bal, side=None):
    side = rng.randint(0, 1) if side is None else side
    w = []
    for i in range(m):
        if rng.random() < p_half: e1, e2 = rng.choice(HALF)
        else:
            e1, e2 = rng.choice(FULL)
            if rng.random() < p_bal: e2 = e1
        w.append((side, e1, e2)); side = 1 - side
    return w
ok = True; n = 0; dead = 0; maxm = 0
for t in range(4000):
    m = rng.randint(4, 40); w = random_word(m, rng.choice((0.1, 0.3, 0.6)), rng.choice((0.0, 0.5, 1.0)))
    d = exact_depth(w); am, ad = alive_matrix(w), alive_direction(w)
    ok &= am == ad and (d == m) == am and d <= m
    n += 1; dead += not am; maxm = max(maxm, m)
gate(f"W1 deep: {n} random alternating block words up to {maxm} blocks: the same agreement", ok, f"top term dead in {dead}")

print("== part W2: cyclic words and the rotation that cuts the only cancelling pair ==")
def cancelling_pairs_cyclic(w):
    """indices a of half blocks such that the pair (half block a, next half block cyclically) has zero transfer; None if fewer than two half blocks"""
    m = len(w); halves = [i for i, (s, e1, e2) in enumerate(w) if not (e1 and e2)]
    if len(halves) < 2: return None, halves
    out = []
    for idx, i in enumerate(halves):
        j = halves[(idx + 1) % len(halves)]
        side, e1, e2 = w[i]; z = 0 if e1 else INF
        pos = (i + 1) % m
        while True:
            z = step_dir(z, *w[pos])
            if pos == j or z is None: break
            pos = (pos + 1) % m
        if z is None: out.append(i)
    return out, halves
ok = True; hist = {}; tested = 0; many = []; n_cyc = 0
for t in range(6000):
    m = 2 * rng.randint(2, 15); w = random_word(m, rng.choice((0.15, 0.4)), rng.choice((0.3, 1.0)))
    canc, halves = cancelling_pairs_cyclic(w); n_cyc += 1
    c = 0 if canc is None else len(canc)
    hist[c] = hist.get(c, 0) + 1
    if c == 0:
        ok &= exact_depth(w) == m; tested += 1
    elif c == 1:
        i = canc[0]; j = halves[(halves.index(i) + 1) % len(halves)]
        rot = w[j:] + w[:j]                              # start at the second half block of the pair: the pair now wraps around the end
        ok &= alive_direction(rot) and exact_depth(rot) == m; tested += 1
    else:
        many.append((c, m, exact_depth(w)))
gate(f"W2 {n_cyc} random cyclic words: with no cancelling pair the word, and with exactly one the cut rotation, has denominator exactly 2^m", ok,
     f"cancelling pairs per word {sorted(hist.items())}; rotations tested {tested}")
zero = [x for x in many if x[2] == 0]
least = min(many, key=lambda x: Fraction(x[2], x[1])) if many else None
print(f"      words with two or more cancelling pairs: {len(many)}; identity among them: {len(zero)}; least depth per block {least[2]} over {least[1]} (pairs {least[0]})")

print("== part W3: census of cancelling segments ==")
names = "ACBD"                                           # half block types: (side 0: A, C), (side 1: B, D)
def half_blocks(side): return [(side, 1, 0), (side, 0, 1)]
for r in range(4):
    tab = {}
    for side in (0, 1):
        for hb in half_blocks(side):
            start = names[2 * side + (0 if hb[1] else 1)]
            end_side = side if r % 2 else 1 - side
            for fulls in itertools.product(FULL, repeat=r):
                z = 0 if hb[1] else INF; s = 1 - side
                for (e1, e2) in fulls:
                    z = step_dir(z, s, e1, e2); s = 1 - s
                for he in half_blocks(end_side):
                    end = names[2 * end_side + (0 if he[1] else 1)]
                    key = start + ">" + end
                    tot, kill = tab.get(key, (0, 0))
                    tab[key] = (tot + 1, kill + (step_dir(z, *he) is None))
    print(f"      r = {r}: cancelling / all, by (first half, last half): " + ", ".join(f"{k} {v[1]}/{v[0]}" for k, v in sorted(tab.items()) if v[1]))
def seg(start, fulls, end):
    side = 0 if start in "AC" else 1
    z = 0 if start in "AB" else INF; s = 1 - side
    for (e1, e2) in fulls: z = step_dir(z, s, e1, e2); s = 1 - s
    he = (s, 1, 0) if end in "AB" else (s, 0, 1)
    return step_dir(z, *he) is None
r0 = {(p, q) for p in "ACBD" for q in ("BD" if p in "AC" else "AC") if seg(p, [], q)}
r1 = all(seg("B", [(a, c)], "B") == (a == c) and seg("C", [(a, c)], "C") == (a == c) and not seg("A", [(a, c)], "A") and not seg("D", [(a, c)], "D")
         and not seg("B", [(a, c)], "D") and not seg("D", [(a, c)], "B") and not seg("A", [(a, c)], "C") and not seg("C", [(a, c)], "A") for (a, c) in FULL)
r2 = all(seg("A", [f1, f2], "B") == (f2[0] == f2[1]) and not seg("A", [f1, f2], "D") and seg("C", [f1, f2], "D") == (f1[0] == f1[1])
         and seg("B", [f1, f2], "A") == (f1[0] == f1[1]) and not seg("D", [f1, f2], "A") and seg("D", [f1, f2], "C") == (f2[0] == f2[1]) for f1 in FULL for f2 in FULL)
gate("W3 r = 0: only A>D and D>A (the commuting pair); r = 1: only B (AC)^c B and C (BD)^b C with a balanced middle; "
     "r = 2: A f g B when g is balanced, B f g A when f is balanced, C f g D when f is balanced, D f g C when g is balanced, never A..D or D..A",
     r0 == {("A", "D"), ("D", "A")} and r1 and r2)

print("== part W4: principal angles of the two parity planes for an odd number of slots ==")
def charpoly(M):
    """Faddeev-LeVerrier, exact; returns coefficients of det(y - M), highest first"""
    n = len(M); c = [Fraction(1)]; Mk = [[Fraction(0)] * n for _ in range(n)]
    I = [[Fraction(int(i == k)) for k in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        Mk = [[sum(M[i][l] * (Mk[l][j] + c[-1] * I[l][j]) for l in range(n)) for j in range(n)] for i in range(n)]
        c.append(-sum(Mk[i][i] for i in range(n)) / k)
    return [int(x) for x in c]
def det_int(M):
    n = len(M)
    if n == 1: return M[0][0]
    return sum((-1) ** c * M[0][c] * det_int([row[:c] + row[c + 1:] for row in M[1:]]) for c in range(n) if M[0][c])
ok = True; shown = []
for N in range(3, 15, 2):
    s = (N - 1) // 2
    Bm = [[1 if k == i or k == i - 1 else 0 for k in range(s)] for i in range(s)]      # odd contact 2i+1 against even contacts 2k+2
    BBt = [[sum(Bm[i][l] * Bm[k][l] for l in range(s)) for k in range(s)] for i in range(s)]
    p = [[1], [1, 0]]
    for n_ in range(2, 2 * s + 1):
        a = p[-1] + [0]; b = [0, 0] + p[-2]
        p.append([x - y for x, y in zip(a, b)])
    q = p[2 * s][0::2]
    ok &= det_int(Bm) in (1, -1) and charpoly(BBt) == q and all(x == 0 for x in p[2 * s][1::2])
    shown.append((N, q))
gate("W4 N = 3 to 13 odd: the matrix between the parity frames is unimodular and the characteristic polynomial of 4 P1 P2 P1 is q_N", ok,
     "; ".join(f"N={N}: {q}" for N, q in shown[:4]))

print("== data: how far the exact denominator falls below the number of blocks ==")
tab = {}
for t in range(4000):
    m = rng.randint(4, 30); w = random_word(m, rng.choice((0.2, 0.5)), rng.choice((0.5, 1.0)))
    # skip words with an adjacent commuting pair of half blocks A, D: they are not block-minimal
    if any((not (w[i][1] and w[i][2])) and (not (w[i + 1][1] and w[i + 1][2])) and step_dir(0 if w[i][1] else INF, *w[i + 1]) is None for i in range(m - 1)): continue
    z = None; started = False; c = 0
    for (side, e1, e2) in w:                             # count cancelling pairs along the linear word, restarting after each
        if not started:
            if e1 and e2: continue
            started = True; z = 0 if e1 else INF
        else:
            z2 = step_dir(z, side, e1, e2)
            if z2 is None: c += 1; z = 0 if e1 else INF
            else: z = z2
    d = exact_depth(w)
    tab.setdefault(c, {}); tab[c][m - d] = tab[c].get(m - d, 0) + 1
for c in sorted(tab): print(f"      cancelling pairs {c}: (blocks minus depth, words) {sorted(tab[c].items())}")

print("== data: how many levels a single cancelling segment costs (segment taken as a word of r + 2 blocks; all exponents for r up to 3, half-block exponents 1 for r = 4) ==")
depth_tab = {}; examples = {}
for r in range(5):
    for side in (0, 1):
        for first in (True, False):
            start = names[2 * side + (0 if first else 1)]
            end_side = side if r % 2 else 1 - side
            for fulls in itertools.product(FULL, repeat=r):
                z = 0 if first else INF; s = 1 - side
                for (e1, e2) in fulls:
                    z = step_dir(z, s, e1, e2); s = 1 - s
                for last_first in (True, False):
                    he = (end_side, 1, 0) if last_first else (end_side, 0, 1)
                    if step_dir(z, *he) is not None: continue
                    end = names[2 * end_side + (0 if last_first else 1)]
                    for ea in (range(1, 5) if r <= 3 else (1,)):
                        for eb in (range(1, 5) if r <= 3 else (1,)):
                            w = [(side, ea, 0) if first else (side, 0, ea)]
                            s2 = 1 - side
                            for (e1, e2) in fulls: w.append((s2, e1, e2)); s2 = 1 - s2
                            w.append((end_side, eb, 0) if last_first else (end_side, 0, eb))
                            cost = len(w) - exact_depth(w)
                            key = (r, start + ">" + end)
                            depth_tab.setdefault(key, {}); depth_tab[key][cost] = depth_tab[key].get(cost, 0) + 1
                            if cost >= 2 and (r, cost) not in examples: examples[(r, cost)] = w
for key in sorted(depth_tab): print(f"      r = {key[0]}, {key[1]}: (levels lost, words) {sorted(depth_tab[key].items())}")
lett = "ACBD"
def show(w): return " ".join((f"{lett[2 * s]}^{e1}" if e1 else "") + (f"{lett[2 * s + 1]}^{e2}" if e2 else "") for (s, e1, e2) in w)
for key in sorted(examples): print(f"      first segment with r = {key[0]} losing {key[1]} levels: {show(examples[key])}")
gate("the commuting pair and the balanced diamonds lose exactly one level", all(set(v) == {1} for k, v in depth_tab.items() if k[0] <= 1))
print(f"      all segments counted: {sum(sum(v.values()) for v in depth_tab.values())}; levels lost, over all of them: {sorted(set(c for v in depth_tab.values() for c in v))}")

print(f"\nFAILS {FAILS}")
sys.exit(1 if FAILS else 0)
