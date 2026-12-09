#!/usr/bin/env python3
"""Exact audit of the playback construction for the H3 -> U factor equation.

NON-CANONICAL. Standard library only, exact integer arithmetic.
Each check prints PASS or FAIL; the exit code is the number of failures.

Claim audited: with an unrestricted preparation, the unchanged H3 law, stride
one and one fixed readout of depth two satisfy Pi(H^k x(psi)) = U^k(0, psi) for
0 <= k <= N and every checkpoint psi, merging included, with B never firing.
The prepared state x(psi) stores the future checkpoints of psi; nothing is
computed.  The construction therefore shows that the factor equation alone,
with a free preparation, is not a meaningful question.

Ring elements are integer 4-tuples in the basis 1, rho, rho^2, rho^3 of
O = Z[rho], rho a primitive fifth root of unity (rho = j^2, J = 1 + rho).
The H3 tick is re-implemented from canon/CANON.md 18578-18606 exactly as in
audit_h3.py, where it is compared with the executable kernel.

Parts:
  A  delay line: in one column with r0 = r2 and CLK = CORR = 0, all vertical
     pairs are refused except one admitted contact that moves one row per
     tick; the read row first changes exactly at the chosen tick t, t = 1..25;
  B  pair: two columns that differ only in the residue of one row have equal
     admission words; the difference of digit 1 of their read rows is 0 before tick t,
     a nonzero multiple of the residue difference at tick t, and linear in it;
  C  playback for N = 5: one complete field per checkpoint with 8 N pairs (six
     checkpoint coordinates and two counter digits) and six static input rows;
     the fixed readout reproduces U^k(0, psi) and the counter for 0 <= k <= N
     on directly simulated complete fields (a sample that contains two
     checkpoints merged by the first native step), B never fires and the
     accounts are conserved; through the measured response matrix the same
     holds for all 15625 checkpoints;
  D  recurrent form with an input window, N = 4: the prepared state depends on
     the input only in 6 N + 6 window slots that each hold one checkpoint
     coordinate; the rest, including the timing, is common to all inputs; one
     fixed readout whose coefficients store the clock-driven schedule
     reproduces U^k(3, psi) on the whole reachable sheet.  This is linear
     bookkeeping, possible because the number of copies and of read slots
     grows with the horizon.
"""
from itertools import product

FAILS = 0


def check(name, ok):
    global FAILS
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAILS += 1


# ---- O = Z[rho] -------------------------------------------------------------
ZERO, ONE, RHO = (0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0)


def red(c):
    c = list(c) + [0] * (9 - len(c))
    for k in range(8, 4, -1):
        c[k - 5] += c[k]
        c[k] = 0
    return tuple(c[i] - c[4] for i in range(4))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def scal(n, a):
    return tuple(n * x for x in a)


def mul(a, b):
    c = [0] * 9
    for i, x in enumerate(a):
        if x:
            for k, y in enumerate(b):
                c[i + k] += x * y
    return red(c)


def conj(a):
    c = [0] * 9
    for i, x in enumerate(a):
        c[(-i) % 5] += x
    return red(c)


def h(a):
    return mul(a, conj(a))


def q(a):
    return (5 * sum(x * x for x in a) - sum(a) ** 2) // 2


def even(a):
    return all(x % 2 == 0 for x in a)


def half(a):
    return tuple(x // 2 for x in a)


def res(a):                                  # residue modulo lambda (rho -> 1)
    return sum(a) % 5


def cls(a):                                  # class modulo 2O
    return tuple(x % 2 for x in a)


RHO_INV = red((0, 0, 0, 0, 1))
J = add(ONE, RHO)
I_ = scal(-1, add(RHO, (0, 0, 0, 1)))
T = h(J)
PI = sub(ONE, RHO)                           # a generator of the prime above 5


def div_pi(d):
    """d / (1 - rho) for d divisible by 1 - rho:  z = -(a0, a0+a1, a0+a1+a2, a0+a1+a2+a3) shifted"""
    # (1 - rho) z = d with z = (z0, z1, z2, z3): solve by back substitution over Z
    # (1 - rho)(z0 + z1 r + z2 r^2 + z3 r^3) = (z0 + z3) + (z1 - z0 + z3) r + (z2 - z1 + z3) r^2 + (z3 - z2 + z3) r^3
    # the system is unimodular up to the factor 5; use exact rational elimination
    from fractions import Fraction as F
    cols = [mul(PI, tuple(int(i == k) for i in range(4))) for k in range(4)]
    m = [[F(cols[k][i]) for k in range(4)] + [F(d[i])] for i in range(4)]
    for c in range(4):
        p = next(i for i in range(c, 4) if m[i][c] != 0)
        m[c], m[p] = m[p], m[c]
        m[c] = [x / m[c][c] for x in m[c]]
        for i in range(4):
            if i != c and m[i][c] != 0:
                m[i] = [x - m[i][c] * y for x, y in zip(m[i], m[c])]
    z = [m[i][4] for i in range(4)]
    assert all(v.denominator == 1 for v in z), "not divisible by 1 - rho"
    return tuple(int(v) for v in z)


# ---- the complete H3 law (canon/CANON.md 18578-18606) -----------------------
def contact(a, b, unit=RHO):
    delta = sub(a, b)
    if not even(delta):
        return a, b, False
    mid, dif = half(add(a, b)), mul(unit, half(delta))
    return add(mid, dif), sub(mid, dif), True


def tick(field, nx, ny, p):
    out = {s: list(v) for s, v in field.items()}
    admitted = []                            # the admission word of this tick
    for x in range(nx):
        for k in range(ny // 2):
            y0, y1 = (p + 2 * k) % ny, (p + 2 * k + 1) % ny
            for lane in range(3):
                a, b, ok = contact(field[(x, y0)][lane], field[(x, y1)][lane])
                out[(x, y0)][lane], out[(x, y1)][lane] = a, b
                admitted.append(ok)
    for y in range(ny):
        for k in range(nx // 2):
            x0, x1 = (p + 2 * k) % nx, (p + 2 * k + 1) % nx
            a, b, ok = contact(field[(x0, y)][3], field[(x1, y)][3])
            out[(x0, y)][3], out[(x1, y)][3] = a, b
            admitted.append(ok)
    fired = 0
    for s, (r0, r2, clk, corr) in list(out.items()):
        if not even(sub(r0, r2)) or not even(sub(clk, corr)):
            continue
        d, f = half(sub(r0, r2)), half(sub(clk, corr))
        mc, fc = half(add(r0, r2)), half(add(clk, corr))
        if d != ZERO and h(f) == mul(T, h(d)):
            d, f, fired = mul(J, d), mul(I_, f), fired + 1
        elif f != ZERO and h(d) == mul(T, h(f)):
            d, f, fired = mul(I_, d), mul(J, f), fired + 1
        else:
            continue
        out[s] = [add(mc, d), sub(mc, d), add(fc, f), sub(fc, f)]
    return out, 1 - p, tuple(admitted), fired


def accounts(field):
    qm = qr = qh = ZERO
    for cell in field.values():
        qm, qr = add(qm, add(cell[0], cell[1])), add(qr, add(cell[2], cell[3]))
        for v in cell:
            qh = add(qh, h(v))
    return qm, qr, qh, sum(q(v) for cell in field.values() for v in cell)


# ---- the delay line ---------------------------------------------------------
CA, CB = (1, 0, 0, 0), (0, 1, 0, 0)          # the two fuse classes modulo 2O
WALL = ((1, 1, 0, 0), (0, 0, 1, 1))          # wall classes by row parity, never admitted


def unit_mod2(target):
    return next(e for e in product(range(2), repeat=4) if cls(mul(PI, e)) == cls(target))


def fuse_column(t, ny):
    """Exact values of one column whose read row first changes at tick t >= 1.

    The read row is row a = (t - 1) mod 2, the fuse occupies rows a+1 .. a+L with L = t - 1 and the
    igniter is row a+L+1.  Classes alternate CA / CB along the fuse, so every pair is refused, except
    that the igniter has the class of row a+L.  Going from the igniter towards the read row, each
    value is fixed modulo 4 so that the admitted contact hands the next row the class of its
    neighbour: with w the value that arrives and v the row value, the row becomes v + (1 - rho) e,
    e = (w - v)/2, and e is chosen modulo 2.  Returns (column values, read row, row whose residue is free).
    """
    a, length = (t - 1) % 2, t - 1
    c = lambda k: CA if k % 2 else CB      # class of the row at distance k from the read row
    col = {y: WALL[y % 2] for y in range(ny)}
    w = c(length)                          # igniter value: any element of the class of row a+L
    col[a + length + 1] = w
    for k in range(length, 0, -1):
        e0 = unit_mod2(sub(c(k - 1), c(k)))
        v = sub(w, scal(2, e0))
        col[a + k] = v
        w = add(v, mul(PI, half(sub(w, v))))
    col[a] = w                             # read row: equal to the arriving value, so it is admitted
    return col, a, a + 1


def column_field(col, ny, shift_row=None, shift=ZERO):
    field = {}
    for x in range(2):
        for y in range(ny):
            v = col[y] if x == 0 else ZERO
            if x == 0 and y == shift_row:
                v = add(v, shift)
            field[(x, y)] = [v, v, ZERO, ZERO]
    return field


N = 5
TMAX = 25
print("== A. delay line ==")
ok_time = ok_b = True
for t in range(1, TMAX + 1):
    ny = t + 5 + (t + 5) % 2
    col, read_row, free_row = fuse_column(t, ny)
    big = 2 ** (t + 8)                     # a change by a multiple of big leaves all parities alone
    field = column_field(col, ny, free_row, scal(big, ONE))
    p, first = 0, None
    for k in range(1, t + 3):
        before = field[(0, read_row)][0]
        field, p, _, fired = tick(field, 2, ny, p)
        ok_b &= fired == 0
        if first is None and field[(0, read_row)][0] != before:
            first = k
    ok_time &= first == t
check(f"the read row first changes exactly at tick t, for t = 1..{TMAX}", ok_time)
check("B never fires in a delay line", ok_b)

print("== B. pair response ==")


def pair_response(t, ny, horizon, delta):
    """digit 1 of (read row of column A) - (read row of column B), per tick 0..horizon;
    the columns differ only in the residue of the free row, by delta"""
    col, read_row, free_row = fuse_column(t, ny)
    big = 2 ** (horizon + 8)
    mult = next(m for m in range(5) if (big * m) % 5 == delta % 5)
    fa = column_field(col, ny, free_row, scal(big * mult, ONE))
    fb = column_field(col, ny)
    pa = pb = 0
    out = [res(div_pi(sub(fa[(0, read_row)][0], fb[(0, read_row)][0])))]
    same_word = True
    for _ in range(horizon):
        fa, pa, adm_a, fired_a = tick(fa, 2, ny, pa)
        fb, pb, adm_b, fired_b = tick(fb, 2, ny, pb)
        same_word &= fired_a == fired_b == 0 and adm_a == adm_b
        out.append(res(div_pi(sub(fa[(0, read_row)][0], fb[(0, read_row)][0]))))
    return out, same_word


NY = N + 5 + (N + 5) % 2
RESP = {}
ok_zero = ok_lin = ok_first = True
for t in range(1, N + 1):
    r1, _ = pair_response(t, NY, N, 1)
    RESP[t] = r1
    ok_zero &= not any(r1[:t])
    ok_first &= r1[t] != 0
    for delta in range(5):
        rd, same = pair_response(t, NY, N, delta)
        ok_lin &= same and rd == [(delta * v) % 5 for v in r1]
check(f"read difference is 0 before tick t and nonzero at tick t, t = 1..{N}: "
      f"{ {t: RESP[t] for t in RESP} }", ok_zero and ok_first)
check("read difference is linear in the residue difference; the two columns have equal admission words "
      "and B never fires", ok_lin)
ok_long = True
for t in (7, 12, 18, 25):
    ny = t + 5 + (t + 5) % 2
    r1, _ = pair_response(t, ny, t + 1, 1)
    ok_long &= not any(r1[:t]) and r1[t] != 0
check("the same holds at t = 7, 12, 18, 25", ok_long)

print("== C. playback of the native update, N = 5 ==")


def g(k, x):
    p1, p4, q1, q4, qq, r = x
    if k == 0:
        y = (p4, p1, q4, q1, qq, r)
    elif k == 1:
        y = (-q1, -q4, -p1, -p4, -qq, -r)
    elif k == 2:
        y = (2 - q1, 1 - q4 + r, 2 - p1, 1 - p4 - r, 1 - qq, -r)
    elif k == 3:
        y = (2 - p1, 1 - p4, 3 - q1, 4 - q4, 1 - qq, 1 - r)
    else:
        y = (2 - p1, 1 - p4, 3 - q1, 4 - q4, 2 - qq, 1 - r)
    return tuple(c % 5 for c in y)


def theta(n):
    return bin(n).count("1") % 2


def native(psi, steps):
    seq = [psi]
    for n in range(steps):
        psi = g((sum(psi) + 2 * theta(n)) % 5, psi)
        seq.append(psi)
    return seq


COORDS = 8                                  # six checkpoint coordinates and two base-5 counter digits;
#                                             two digits serve horizons N < 25, in general d digits with 5^d > N
BIG = 2 ** (N + 8)


def targets(psi):
    """prescribed sequences of the eight read coordinates at ticks 0..N"""
    seq = native(psi, N)
    return [[seq[k][c] for k in range(N + 1)] for c in range(6)] + \
           [[k % 5 for k in range(N + 1)], [(k // 5) % 5 for k in range(N + 1)]]


def digits(psi):
    """residue differences delta[c][t] chosen successively (unit lower-triangular system)"""
    tg = targets(psi)
    out = []
    for c in range(COORDS):
        base = tg[c][0]
        d = {}
        for t in range(1, N + 1):
            have = (base + sum(d[s] * RESP[s][t] for s in d)) % 5
            d[t] = ((tg[c][t] - have) * pow(RESP[t][t], 3, 5)) % 5      # x^3 = x^-1 in F_5
        out.append(d)
    return out


def layout():
    """columns: for coordinate c and tick t the pair occupies columns 2 (c N + t - 1) and +1;
    the last two columns hold the static input rows"""
    return 2 * COORDS * N + 2


NX = layout()


def static_slot(c):
    """slot that holds the value of read coordinate c at tick 0 (even rows of the last two columns)"""
    return NX - 2 + c // (NY // 2), 2 * (c % (NY // 2))


def prepared(psi):
    """the complete prepared field x(psi) and the list of read instructions"""
    field = {(x, y): [ZERO, ZERO, ZERO, ZERO] for x in range(NX) for y in range(NY)}
    reads = []                              # (coordinate, column A, column B, read row)
    dg = digits(psi)
    for c in range(COORDS):
        for t in range(1, N + 1):
            col, read_row, free_row = fuse_column(t, NY)
            xa = 2 * (c * N + t - 1)
            mult = next(m for m in range(5) if (BIG * m) % 5 == dg[c][t])
            for y in range(NY):
                va = add(col[y], scal(BIG * mult, ONE)) if y == free_row else col[y]
                field[(xa, y)] = [va, va, ZERO, ZERO]
                field[(xa + 1, y)] = [col[y], col[y], ZERO, ZERO]
            reads.append((c, xa, xa + 1, read_row))
    # static slots: wall classes, never admitted; the slot of coordinate c has residue target_c(0)
    tg = targets(psi)
    for x in (NX - 2, NX - 1):
        for y in range(NY):
            field[(x, y)] = [WALL[y % 2], WALL[y % 2], ZERO, ZERO]
    for c in range(COORDS):
        x, y = static_slot(c)
        v = field[(x, y)][0]
        mult = next(m for m in range(5) if (res(v) + BIG * m) % 5 == tg[c][0])
        v = add(v, scal(BIG * mult, ONE))
        field[(x, y)] = [v, v, ZERO, ZERO]
    return field, reads


def readout(field, reads):
    """the fixed readout: residue of the static slot plus the sum of the pair reads (digit 1 differences)"""
    out = [res(field[static_slot(c)][0]) for c in range(COORDS)]
    for c, xa, xb, row in reads:
        out[c] = (out[c] + res(div_pi(sub(field[(xa, row)][0], field[(xb, row)][0])))) % 5
    return tuple(out[:6]), out[6] + 5 * out[7]


heads = list(product(range(5), repeat=6))
# two different checkpoints merged by the first native step
first_image = {}
merging = None
for x in heads:
    y = g(sum(x) % 5, x)
    if y in first_image:
        merging = (first_image[y], x)
        break
    first_image[y] = x
sample = list(merging) + heads[::977][:18] + [(0, 0, 0, 0, 0, 0), (4, 4, 4, 4, 4, 4)]
ok_factor = ok_counter = ok_b = ok_acc = ok_reads = ok_word = True
reads_ref = word_ref = None
for psi in sample:
    field, reads = prepared(psi)
    reads_ref = reads_ref or reads
    ok_reads &= reads == reads_ref          # the readout does not depend on the input
    acc0 = accounts(field)
    seq = native(psi, N)
    p, words = 0, []
    for k in range(N + 1):
        head, counter = readout(field, reads)
        ok_factor &= head == seq[k]
        ok_counter &= counter == k
        if k < N:
            field, p, word, fired = tick(field, NX, NY, p)
            words.append(word)
            ok_b &= fired == 0
            ok_acc &= accounts(field) == acc0
    word_ref = word_ref or words
    ok_word &= words == word_ref            # the whole prepared set is one common-word piece
check(f"merging pair in the sample: {merging[0]} and {merging[1]} have the same first image",
      native(merging[0], 1)[1] == native(merging[1], 1)[1] and merging[0] != merging[1])
check(f"{len(sample)} complete fields of {NX} x {NY} sites simulated directly: the fixed readout equals "
      f"U^k(0, psi) for 0 <= k <= {N}", ok_factor)
check("the counter read from the state equals k", ok_counter)
check("the readout instructions are the same for every input", ok_reads)
check("the admission words of all ticks are the same for every input in the sample", ok_word)
check("B never fires and Qm, Qr, Qh, Q are conserved", ok_b and ok_acc)
field, reads = prepared(sample[0])
check(f"resources at N = {N}: {NX} x {NY} sites, {2 * len(reads) + COORDS} read slots, "
      f"complete account Q = {accounts(field)[3]}", True)

# all 15625 checkpoints through the measured response: the successive choice always exists and the
# predicted readout is the native sequence
bad = 0
for psi in heads:
    dg, tg = digits(psi), targets(psi)
    for c in range(COORDS):
        for k in range(N + 1):
            if (tg[c][0] + sum(dg[c][t] * RESP[t][k] for t in dg[c])) % 5 != tg[c][k]:
                bad += 1
check("all 15625 checkpoints: the response matrix gives the native sequence and the counter at every tick", bad == 0)

print("== D. recurrent form with an input window: linear bookkeeping, N = 4 ==")
# Preparation: common to all inputs except a window of 6 N + 6 slots, each holding one checkpoint
# coordinate as a residue.  For coordinate j and tick t the pair (j, t) differs between its two columns
# by the residue psi_j, so its read is psi_j m_t(k); "unit" pairs differ by 1; counter pairs as in C.
# The fixed readout is  head = static + sum_t alpha_t (reads of the pairs (., t)) + sum_t beta_t unit_t.
N0, ND = 3, 4
SHEET = [x for x in heads if sum(x) % 5 == (4 - 3 * theta(N0 - 1)) % 5]


def native_from(n0, psi, steps):
    seq = [psi]
    for n in range(n0, n0 + steps):
        psi = g((sum(psi) + 2 * theta(n)) % 5, psi)
        seq.append(psi)
    return seq


IDM = [[int(i == j) for j in range(6)] for i in range(6)]
SWP = [[0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0], [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0],
       [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]]


def apply(m, v):
    return tuple(sum(m[i][j] * v[j] for j in range(6)) % 5 for i in range(6))


def affine_form(k):
    """W_k in {I, -I, S, -S} and t_k with psi_k = W_k psi_0 + t_k on the whole sheet"""
    for base in (IDM, SWP):
        for sign in (1, -1):
            w = [[(sign * v) % 5 for v in row] for row in base]
            x0 = SHEET[0]
            tk = tuple((a - b) % 5 for a, b in zip(native_from(N0, x0, k)[k], apply(w, x0)))
            if all(native_from(N0, x, k)[k] == tuple((a + b) % 5 for a, b in zip(apply(w, x), tk))
                   for x in SHEET):
                return w, tk
    return None


FORMS = [affine_form(k) for k in range(ND + 1)]
check(f"on the sheet at counter {N0} (3125 checkpoints): psi_k = W_k psi_0 + t_k with W_k in {{I,-I,S,-S}}, "
      f"k = 0..{ND}", all(f is not None for f in FORMS))
NYD = ND + 5 + (ND + 5) % 2
RESPD = {t: pair_response(t, NYD, ND, 1)[0] for t in range(1, ND + 1)}
# successive choice of the fixed readout coefficients alpha_t (6 x 6) and beta_t (6)
ALPHA, BETA = {}, {}
for k in range(1, ND + 1):
    w, tk = FORMS[k]
    inv = pow(RESPD[k][k], 3, 5)
    ALPHA[k] = [[((w[i][j] - IDM[i][j] - sum(ALPHA[t][i][j] * RESPD[t][k] for t in ALPHA)) * inv) % 5
                 for j in range(6)] for i in range(6)]
    BETA[k] = [((tk[i] - sum(BETA[t][i] * RESPD[t][k] for t in BETA)) * inv) % 5 for i in range(6)]
BIGD = 2 ** (ND + 8)
NXD = 2 * (6 * ND + ND + 2 * ND) + 2          # data pairs, unit pairs, counter pairs, static columns


def static_slot_d(c):
    return NXD - 2 + c // (NYD // 2), 2 * (c % (NYD // 2))


def counter_digits():
    out = []
    for seq in ([k % 5 for k in range(ND + 1)], [(k // 5) % 5 for k in range(ND + 1)]):
        d = {}
        for t in range(1, ND + 1):
            have = (seq[0] + sum(d[u] * RESPD[u][t] for u in d)) % 5
            d[t] = ((seq[t] - have) * pow(RESPD[t][t], 3, 5)) % 5
        out.append(d)
    return out


def prepared_window(psi):
    field = {(x, y): [ZERO, ZERO, ZERO, ZERO] for x in range(NXD) for y in range(NYD)}
    window, reads = [], {}
    cd = counter_digits()

    def place(index, t, delta):
        col, read_row, free_row = fuse_column(t, NYD)
        xa = 2 * index
        mult = next(m for m in range(5) if (BIGD * m) % 5 == delta % 5)
        for y in range(NYD):
            va = add(col[y], scal(BIGD * mult, ONE)) if y == free_row else col[y]
            field[(xa, y)] = [va, va, ZERO, ZERO]
            field[(xa + 1, y)] = [col[y], col[y], ZERO, ZERO]
        return (xa, xa + 1, read_row), (xa, free_row)

    index = 0
    for j in range(6):
        for t in range(1, ND + 1):
            reads[("data", j, t)], slot = place(index, t, psi[j])
            window.append(slot)                # the only pair slot that depends on the input
            index += 1
    for t in range(1, ND + 1):
        reads[("unit", t)], _ = place(index, t, 1)
        index += 1
    for c in range(2):
        for t in range(1, ND + 1):
            reads[("count", c, t)], _ = place(index, t, cd[c][t])
            index += 1
    for x in (NXD - 2, NXD - 1):
        for y in range(NYD):
            field[(x, y)] = [WALL[y % 2], WALL[y % 2], ZERO, ZERO]
    for c in range(6):
        x, y = static_slot_d(c)
        v = field[(x, y)][0]
        mult = next(m for m in range(5) if (res(v) + BIGD * m) % 5 == psi[c])
        field[(x, y)] = [add(v, scal(BIGD * mult, ONE))] * 2 + [ZERO, ZERO]
        window.append((x, y))
    return field, reads, window


def pair_read(field, spec):
    xa, xb, row = spec
    return res(div_pi(sub(field[(xa, row)][0], field[(xb, row)][0])))


def readout_window(field, reads):
    head = [res(field[static_slot_d(c)][0]) for c in range(6)]
    for t in range(1, ND + 1):
        data = [pair_read(field, reads[("data", j, t)]) for j in range(6)]
        unit = pair_read(field, reads[("unit", t)])
        for i in range(6):
            head[i] = (head[i] + sum(ALPHA[t][i][j] * data[j] for j in range(6)) + BETA[t][i] * unit) % 5
    digits_ = [sum(cd_t for cd_t in [pair_read(field, reads[("count", c, t)]) for t in range(1, ND + 1)]) % 5
               for c in range(2)]
    return tuple(head), N0 + digits_[0] + 5 * digits_[1]


sample_d = SHEET[::271][:12]
ok_f = ok_c = ok_b = ok_common = True
ref = None
for psi in sample_d:
    field, reads, window = prepared_window(psi)
    blank, _, _ = prepared_window(SHEET[0])
    # outside the window the prepared state is the same for every input
    ok_common &= all(field[s] == blank[s] for s in field if s not in set(window))
    seq = native_from(N0, psi, ND)
    p = 0
    for k in range(ND + 1):
        head, counter = readout_window(field, reads)
        ok_f &= head == seq[k]
        ok_c &= counter == N0 + k
        if k < ND:
            field, p, _, fired = tick(field, NXD, NYD, p)
            ok_b &= fired == 0
check(f"{len(sample_d)} complete fields of {NXD} x {NYD} sites simulated directly: the fixed readout equals "
      f"U^k({N0}, psi) for 0 <= k <= {ND} and the counter is read from the state", ok_f and ok_c)
check(f"outside a window of {6 * ND + 6} slots the prepared state is the same for every input; "
      "B never fires", ok_common and ok_b)
bad = 0
for psi in SHEET:
    seq = native_from(N0, psi, ND)
    for k in range(ND + 1):
        pred = list(psi)
        for t in range(1, ND + 1):
            for i in range(6):
                pred[i] = (pred[i] + sum(ALPHA[t][i][j] * psi[j] * RESPD[t][k] for j in range(6))
                           + BETA[t][i] * RESPD[t][k]) % 5
        bad += tuple(pred) != seq[k]
check("all 3125 checkpoints of the sheet through the response matrix", bad == 0)

print(f"FAILS={FAILS}")
raise SystemExit(FAILS)
