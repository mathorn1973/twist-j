#!/usr/bin/env python3
"""Exact audit of the fixed-register construction with a compiled contact schedule.

NON-CANONICAL. Standard library only, exact integer arithmetic.
Each check prints PASS or FAIL; the exit code is the number of failures.

Claim audited (recurrent form): if the common preparation may contain a
precomputed schedule of contacts and a fixed number of copies of each input
coordinate may be stored at launch, the unchanged H3 law realizes the native
checkpoint sequence on a whole reachable sheet for a finite horizon N, with

  - one register of 300 slots (row 0, both matter rails, of 150 columns), at
    the same places for every horizon, filled once with the fixed alphabet
    e(u) = 16 j^(-u);
  - stride 10 and one fixed affine read of the digits of the register
    modulo lambda^3, with weights that do not depend on the horizon;
  - a counter read from the state (the radius of a spreading impulse);
  - the same initial Qh and Q for every input, and B never firing.

The schedule of the clock is compiled into the common preparation.  The audit
does not show that H3 derives the schedule; it shows that a stored schedule
suffices.

Ring elements are integer 4-tuples in the basis 1, rho, rho^2, rho^3 of
O = Z[rho], rho = j^2, j = rho^3, lambda = 1 - j, D = 1 - rho.  The H3 tick is
re-implemented from canon/CANON.md 18578-18606 as in audit_h3.py.

Parts:
  A  five admitted contacts of one pair are the identity (rho^5 = 1);
  B  the programmable pair: for several programs, both port digits and all five
     symbols, the inner pair admits exactly in the blocks whose program bit is
     one, the admission word is the same for all inputs, the gate output is
     b_k (r - u), B never fires, the accounts are conserved, and Qh and Q do not
     depend on the input;
  C  the compiled sheet for (n_0, N) = (3, 3) and (8, 3): all 3125 checkpoints
     through measured gate responses, and two complete fields of 152 columns
     simulated directly with the counter read from the state;
  D  the finite facts behind two statements that delimit the construction:
     the mixed difference of the first native step (merging), and the two
     lemmas of the depth-two obstruction under exactly equal Q.
"""
from itertools import product

FAILS = 0


def check(name, ok):
    global FAILS
    print(("PASS " if ok else "FAIL ") + name, flush=True)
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


J = add(ONE, RHO)
I_ = scal(-1, add(RHO, (0, 0, 0, 1)))
T_ = h(J)
D = sub(ONE, RHO)
LAM = sub(ONE, (0, 0, 0, 1))                 # lambda = 1 - j = 1 - rho^3


def digits3(z):
    """digits 0, 1, 2 of z with respect to lambda: rho = (1 - lambda)^2, so expand
    sum a_i (1 - lambda)^(2 i) as a polynomial in lambda modulo 5 (valid below lambda^4)"""
    poly = [0, 0, 0]
    for i, a in enumerate(z):
        term = [1, 0, 0]
        for _ in range(2 * i):
            term = [term[0], (term[1] - term[0]) % 5, (term[2] - term[1]) % 5]
        poly = [(p + a * t) % 5 for p, t in zip(poly, term)]
    return poly


# ---- the complete H3 law (canon/CANON.md 18578-18606) -----------------------
def contact(a, b):
    delta = sub(a, b)
    if not even(delta):
        return a, b, False
    mid, dif = half(add(a, b)), mul(RHO, half(delta))
    return add(mid, dif), sub(mid, dif), True


def tick(field, nx, ny, p):
    out = {s: list(v) for s, v in field.items()}
    word = []
    for x in range(nx):
        for k in range(ny // 2):
            y0, y1 = (p + 2 * k) % ny, (p + 2 * k + 1) % ny
            for lane in range(3):
                a, b, ok = contact(field[(x, y0)][lane], field[(x, y1)][lane])
                out[(x, y0)][lane], out[(x, y1)][lane] = a, b
                word.append(ok)
    for y in range(ny):
        for k in range(nx // 2):
            x0, x1 = (p + 2 * k) % nx, (p + 2 * k + 1) % nx
            a, b, ok = contact(field[(x0, y)][3], field[(x1, y)][3])
            out[(x0, y)][3], out[(x1, y)][3] = a, b
            word.append(ok)
    fired = 0
    for s, (r0, r2, clk, corr) in list(out.items()):
        if not even(sub(r0, r2)) or not even(sub(clk, corr)):
            continue
        d, f = half(sub(r0, r2)), half(sub(clk, corr))
        mc, fc = half(add(r0, r2)), half(add(clk, corr))
        if d != ZERO and h(f) == mul(T_, h(d)):
            d, f, fired = mul(J, d), mul(I_, f), fired + 1
        elif f != ZERO and h(d) == mul(T_, h(f)):
            d, f, fired = mul(I_, d), mul(J, f), fired + 1
        else:
            continue
        out[s] = [add(mc, d), sub(mc, d), add(fc, f), sub(fc, f)]
    return out, 1 - p, tuple(word), fired


def accounts(field):
    qm = qr = qh = ZERO
    for cell in field.values():
        qm, qr = add(qm, add(cell[0], cell[1])), add(qr, add(cell[2], cell[3]))
        for v in cell:
            qh = add(qh, h(v))
    return qm, qr, qh, sum(q(v) for cell in field.values() for v in cell)


print("== A. five admitted contacts are the identity ==")
ok5 = True
for a, b in (((6, 0, 2, 0), (0, 4, 0, -2)), ((16, 0, 0, 0), (0, 0, 0, 0)), ((3, 1, 5, 7), (1, 1, 1, 1))):
    x, y = a, b
    for _ in range(5):
        x, y, admitted = contact(x, y)
        ok5 &= admitted
    ok5 &= (x, y) == (a, b)
check("three even pairs: all five contacts are admitted and the pair returns exactly", ok5)

# ---- the common column: a compiled schedule of contacts ---------------------
STRIDE = 10


def e_symbol(u):                              # 16 j^(-u) = 16 rho^(2u)
    c = [0] * 5
    c[(2 * u) % 5] = 16
    return tuple(c[i] - c[4] for i in range(4))


def common_column(bits, r):
    """Initial values of one column, common to all inputs, for the program bits and port digit r.

    Reference history: row 0 is zero; row 1 (the port) is 0 during blocks whose bit is one and 1
    otherwise, so the inner pair (0, 1) is admitted exactly in those blocks.  The port is rewritten
    at ticks 10 k - 1 through its other edge.  Given the values of one row before and after each of
    its meetings with the next row, the values of the next row follow from the inverse of an
    admitted contact, v = a + 2 (w - a)/D and v' = a + v - w; where a row must not change, the
    next row is chosen a + 1, which is refused.  Repeating this outwards gives the initial column
    modulo M = 2^(T+2).  Residues modulo lambda are then set to 1 everywhere and the second digit
    of the port to r, by adding multiples of M, which changes no parity within the horizon.
    """
    ticks = STRIDE * len(bits)
    modulus = 2 ** (ticks + 2)
    height = 2 * ticks + 8
    inv5 = pow(5, -1, modulus)
    inv_d = tuple((c * inv5) % modulus for c in (4, 3, 2, 1))      # 1/D = (4 + 3 rho + 2 rho^2 + rho^3)/5

    def rm(z):
        return tuple(c % modulus for c in z)

    def across(before, after):
        incoming = rm(add(before, scal(2, mul(inv_d, sub(after, before)))))
        return incoming, rm(sub(add(before, incoming), after))

    def port(t):                              # reference value of row 1 after tick t
        k = (t + 1) // STRIDE
        return ZERO if 1 <= k <= len(bits) and bits[k - 1] == "1" else ONE

    def lift(z, want):
        inv_m = pow(modulus, -1, 5)
        for k, basis in enumerate((ONE, LAM)[:len(want)]):
            fix = ((want[k] - digits3(z)[k]) * inv_m) % 5
            z = add(z, scal(modulus * fix, basis))
        return z

    boundary = {}                             # values of row 2 before and after each odd tick
    for t in range(-ticks - 9, ticks + 10):
        if t % 2 == 0:
            continue
        a, w = port(t - 1), port(t)
        if t % STRIDE == STRIDE - 1:
            boundary[t - 1], boundary[t] = across(a, w)
        else:
            boundary[t - 1] = boundary[t] = add(a, ONE)
    col = [ONE] * height
    col[1] = lift(ONE, (1, r))
    for y in range(2, ticks + 3):
        col[y] = lift(boundary[0], (1,))
        nxt = {}
        for t in range(min(boundary) + 1, max(boundary) + 1):
            if t % 2 == y % 2:
                nxt[t - 1], nxt[t] = across(boundary[t - 1], boundary[t])
        boundary = nxt
    return col


def run_columns(cols, ticks):
    """columns side by side (identical matter rails, zero radiation rails); matching bit starts at 1"""
    nx = len(cols) + len(cols) % 2
    height = len(cols[0])
    field = {(x, y): [ZERO, ZERO, ZERO, ZERO] for x in range(nx) for y in range(height)}
    for x, col in enumerate(cols):
        for y, v in enumerate(col):
            field[(x, y)] = [v, v, ZERO, ZERO]
    acc0 = accounts(field)
    p, fired_total, words = 1, 0, []
    samples, snaps = [[field[(x, 0)][0] for x in range(len(cols))]], [field]
    for s in range(1, ticks + 1):
        field, p, word, fired = tick(field, nx, height, p)
        fired_total += fired
        words.append(word)
        if s % STRIDE == 0:
            samples.append([field[(x, 0)][0] for x in range(len(cols))])
            snaps.append(field)
    return samples, words, fired_total, accounts(field) == acc0, acc0, snaps


print("== B. the programmable pair ==")
ok_gate = ok_word = ok_idle = ok_q = ok_inner = True
strobes = 0
for bits in ("1", "0", "01", "110", "0110"):
    for r in (0, 1):
        ticks = STRIDE * len(bits)
        col, dark = common_column(bits, r), common_column("0" * len(bits), r)
        height = len(col)
        seen = []
        for u in range(5):
            a, b = list(col), list(dark)
            a[0] = b[0] = e_symbol(u)
            samples, words, fired, conserved, acc0, _ = run_columns([a, b], ticks)
            seen.append((words, acc0[2:]))
            ok_idle &= fired == 0 and conserved
            for k in range(1, len(bits) + 1):
                out = (digits3(samples[k][0])[2] - digits3(samples[k][1])[2]) % 5
                ok_gate &= out == (int(bits[k - 1]) * (r - u)) % 5
                strobes += 1
            # the inner pair (rows 0, 1) of the program column: admitted exactly in the blocks with bit one;
            # with matching bit 0 (even ticks) the pair (0, 1) is the first vertical pair of column 0,
            # and each vertical pair contributes three entries (r0, r2, CLK) to the word
            for s in range(1, ticks + 1):
                if s % 2 == 0:
                    k = (s + 1) // STRIDE
                    want = 1 <= k <= len(bits) and bits[k - 1] == "1"
                    ok_inner &= words[s - 1][0] == want
        ok_word &= all(w[0] == seen[0][0] for w in seen)
        ok_q &= all(w[1] == seen[0][1] for w in seen)
check(f"{strobes} strobes: digit two of row 0 minus the idle reference equals b_k (r - u)", ok_gate)
check("the inner pair is admitted exactly in the blocks whose program bit is one", ok_inner)
check("the admission word of every tick is the same for all five inputs", ok_word)
check("B never fires, the accounts are conserved, and Qh and Q do not depend on the input",
      ok_idle and ok_q)
check("q(e(u)) = 512 and h(e(u)) = 256 for all five symbols",
      all(q(e_symbol(u)) == 512 and h(e_symbol(u)) == (256, 0, 0, 0) for u in range(5)))

print("== C. the compiled recurrent sheet ==")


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


def native_from(n0, psi, steps):
    seq = [psi]
    for n in range(n0, n0 + steps):
        psi = g((sum(psi) + 2 * theta(n)) % 5, psi)
        seq.append(psi)
    return seq


ID6 = [[int(i == j) for j in range(6)] for i in range(6)]


def compile_native(n0, horizon):
    """the affine maps psi -> W_k psi + t_k on the sheet, from the generators and the clock only"""
    probes = [(0,) * 6] + [tuple(int(i == j) for i in range(6)) for j in range(6)]
    out = []
    for n in range(n0, n0 + horizon):
        idx = (4 - 3 * theta(n - 1) + 2 * theta(n)) % 5
        probes = [g(idx, x) for x in probes]
        t = probes[0]
        out.append(([[(probes[j + 1][i] - t[i]) % 5 for j in range(6)] for i in range(6)], t))
    return out


def bitstring(values, power):
    return "".join(str((v >> power) & 1) for v in values)


def gate_layout(forms):
    """(input coordinate, port digit, program, output coordinate, weight).  The places, the input
    assignment and the weights are the same for every horizon; only the programs depend on it."""
    gates = []
    for i, j, pw in product(range(6), range(6), range(3)):
        gates.append((j, 0, bitstring([(ID6[i][j] - w[i][j]) % 5 for w, _ in forms], pw), i, 2 ** pw))
    for i, pw in product(range(6), range(3)):
        bits = bitstring([t[i] for _, t in forms], pw)
        gates.append((0, 1, bits, i, 2 ** pw))
        gates.append((0, 0, bits, i, -(2 ** pw)))
    return gates


heads = list(product(range(5), repeat=6))
layouts = []
for n0, horizon in ((3, 3), (8, 3)):
    forms = compile_native(n0, horizon)
    gates = gate_layout(forms)
    layouts.append([(j, r, i, w) for j, r, _, i, w in gates])
    ticks, dark = STRIDE * horizon, "0" * horizon
    cache = {}

    def column(bits, r):
        if (bits, r) not in cache:
            cache[(bits, r)] = common_column(bits, r)
        return list(cache[(bits, r)])

    table = {}
    for r, bits in sorted({(r, b) for _, r, b, _, _ in gates} | {(0, dark)}):
        cols = []
        for u in range(5):
            c = column(bits, r)
            c[0] = e_symbol(u)
            cols.append(c)
        samples, _, fired, conserved, _, _ = run_columns(cols, ticks)
        assert fired == 0 and conserved
        table[(r, bits)] = [[digits3(samples[k][u])[2] for u in range(5)] for k in range(horizon + 1)]
    off = table[(0, dark)]
    sheet = [x for x in heads if sum(x) % 5 == (4 - 3 * theta(n0 - 1)) % 5]
    bad = 0
    for psi in sheet:
        seq = native_from(n0, psi, horizon)
        for k in range(1, horizon + 1):
            out = list(psi)
            for j, r, bits, i, weight in gates:
                out[i] += weight * (table[(r, bits)][k][psi[j]] - off[k][psi[j]])
            bad += tuple(v % 5 for v in out) != seq[k]
    check(f"n_0 = {n0}, N = {horizon}: all {len(sheet)} checkpoints of the sheet through measured gate responses",
          bad == 0 and len(sheet) == 3125)

    accs, ok_direct, ok_counter, ok_b = [], True, True, True
    for psi in (sheet[5], sheet[1900]):
        cols = []
        for j, r, bits, i, weight in gates:
            c = column(bits, r)
            c[0] = e_symbol(psi[j])
            cols.append(c)
        for j in range(6):
            c = column(dark, 0)
            c[0] = e_symbol(psi[j])
            cols.append(c)
        height = len(cols[0])
        clock = [ZERO] * height
        clock[0] = (2 ** ticks, 0, 0, 0)
        cols += [clock, [ZERO] * height]
        samples, _, fired, conserved, acc0, snaps = run_columns(cols, ticks)
        ok_b &= fired == 0 and conserved
        accs.append(acc0[2:])
        seq = native_from(n0, psi, horizon)
        for k in range(horizon + 1):
            row = samples[k]
            refs = row[len(gates):len(gates) + 6]
            out = [digits3(z)[1] for z in refs]
            for slot, (j, r, bits, i, weight) in enumerate(gates):
                out[i] += weight * (digits3(row[slot])[2] - digits3(refs[j])[2])
            ok_direct &= tuple(v % 5 for v in out) == seq[k]
            radius = max((min(y, height - y) for y in range(height) if snaps[k][(150, y)][0] != ZERO), default=0)
            ok_counter &= n0 + radius // STRIDE == n0 + k
    check(f"n_0 = {n0}, N = {horizon}: two complete fields of {len(cols)} x {height} sites simulated directly: "
          "the fixed read of the 300 register slots equals the native checkpoint at every sample", ok_direct)
    check("the counter read from the state equals n_0 + k; B never fires; the accounts are conserved; "
          "Qh and Q are the same for both inputs", ok_counter and ok_b and accs[0] == accs[1])
check("the register places, the input assignment and the read weights are the same for both parameter pairs",
      layouts[0] == layouts[1] and len(layouts[0]) == 144)

print("== D. two statements that delimit the construction ==")
# merger: at counter zero the first output coordinate at the inputs 0, e_1, e_2, e_1 + e_2 has a nonzero
# mixed difference, so it is not a sum of functions of single coordinates
starts = [(0,) * 6, (1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0), (1, 1, 0, 0, 0, 0)]
vals = [g(sum(x) % 5, x)[0] for x in starts]
check(f"first native step at counter zero: first coordinate at 0, e_1, e_2, e_1 + e_2 is {vals}; "
      f"mixed difference {(vals[3] - vals[1] - vals[2] + vals[0]) % 5}",
      vals == [0, 0, 0, 2])
# depth two with exactly equal Q: q(v) modulo 5 is twice the square of the residue of v
ok_res = all(q(v) % 5 == (2 * digits3(v)[0] ** 2) % 5 for v in product(range(-3, 4), repeat=4))
check("q(v) = 2 (residue of v)^2 modulo 5 for all v with coefficients in -3..3", ok_res)
# and every recurrent native step negates the differences of the last two coordinates
ok_neg = True
for n in range(3, 40):
    z = (4 - 3 * theta(n - 1)) % 5
    for a_, b_ in product(range(5), repeat=2):
        x = ((z - a_ - b_) % 5, 0, 0, 0, a_, b_)
        y = x[:4] + (b_, a_)
        fx, fy = (g((sum(v) + 2 * theta(n)) % 5, v) for v in (x, y))
        ok_neg &= tuple((p_ - q_) % 5 for p_, q_ in zip(fx, fy)) == tuple((q_ - p_) % 5 for p_, q_ in zip(x, y))
check("every recurrent native step (counters 3..39) negates the difference of two inputs that swap "
      "their last two coordinates", ok_neg)

print(f"FAILS={FAILS}")
raise SystemExit(FAILS)
