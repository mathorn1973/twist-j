#!/usr/bin/env python3
"""Exact audit of two constructions that the factor question must not admit.

NON-CANONICAL. Standard library only, exact integer arithmetic.
Each check prints PASS or FAIL; the exit code is the number of failures.

1. A computing reader (full form, merging included).  If the readout may be an
   arbitrary exact function of the register, the unchanged H3 law only has to
   keep the input and to mark time.  On a torus of 12 columns and 4N+6 rows,
   with a register of 22 slots at fixed places, the alphabet e(u) = j^u, stride
   2, B never firing and exactly the same initial Q and Qh for all inputs, one
   fixed reader recovers the input and the number k of strides and applies the
   native update k times itself.  The field law computes nothing native.

2. A tape whose addresses carry the schedule.  A common preparation can hold
   one literal clock bit per tape cell, take its values from a fixed finite
   set, be nested in the horizon and change only where the clock bits change,
   and still carry the composed native maps in the positions of its cells.
   The three conditions on a prepared tape are therefore necessary only.  No
   dynamics is supplied that would use such addresses; the point is what the
   three conditions fail to see.

Ring elements are integer 4-tuples in the basis 1, rho, rho^2, rho^3 of
O = Z[rho], rho = j^2, j = rho^3, D = 1 - rho, J = 1 + rho, I = J^-1.  The H3
tick is re-implemented from canon/CANON.md 18578-18606 as in audit_h3.py.

Parts:
  A  the clock identity on the line: the profile A_i = a + 2 i^2,
     B_i = a + 2 (i + I)^2 gains exactly D I in every row in two ticks, with
     every pair admitted;
  B  the clock column and the static column under the complete tick on the
     torus, for N = 1, 2, 3, 5, 8, 12 and all five symbols;
  C  the complete torus simulated directly for N = 1, 2, 3 and twelve inputs
     that include a merging quadruple; then all 15625 inputs for N = 1, 2, 3
     through columns, which are shown not to interact;
  D  the accounts (Q and Qh equal for all inputs, Qm not), the register (nothing
     else depends on the input) and the growth of the common preparation;
  E  tape cells at addresses that encode the composed maps: the three
     conditions hold for N = 1, 2, 3, 8, 25, 64 and starting counters 3..59;
  F  two native facts for a test of response on different clock words.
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
DI = mul(D, I_)                               # the gain of the clock in one stride


# ---- the complete H3 law (canon/CANON.md 18578-18606) -----------------------
def contact(a, b):
    delta = sub(a, b)
    if not even(delta):
        return a, b, False
    mid, dif = half(add(a, b)), mul(RHO, half(delta))
    return add(mid, dif), sub(mid, dif), True


def tick(field, nx, ny, p):
    out = {s: list(v) for s, v in field.items()}
    for x in range(nx):
        for k in range(ny // 2):
            y0, y1 = (p + 2 * k) % ny, (p + 2 * k + 1) % ny
            for lane in range(3):
                a, b, _ = contact(field[(x, y0)][lane], field[(x, y1)][lane])
                out[(x, y0)][lane], out[(x, y1)][lane] = a, b
    for y in range(ny):
        for k in range(nx // 2):
            x0, x1 = (p + 2 * k) % nx, (p + 2 * k + 1) % nx
            a, b, _ = contact(field[(x0, y)][3], field[(x1, y)][3])
            out[(x0, y)][3], out[(x1, y)][3] = a, b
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
    return out, 1 - p, fired


def accounts(field):
    qm = qr = qh = ZERO
    for cell in field.values():
        qm, qr = add(qm, add(cell[0], cell[1])), add(qr, add(cell[2], cell[3]))
        for v in cell:
            qh = add(qh, h(v))
    return qm, qr, qh, sum(q(v) for cell in field.values() for v in cell)


# ---- native U ----------------------------------------------------------------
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


def native_step(n, psi):
    return g((sum(psi) + 2 * theta(n)) % 5, psi)


def native_from(n0, psi, steps):
    for n in range(n0, n0 + steps):
        psi = native_step(n, psi)
    return psi


# ---- the construction ---------------------------------------------------------
def e_symbol(u):                              # j^u = rho^(3u)
    c = [0] * 5
    c[(3 * u) % 5] = 1
    return tuple(c[i] - c[4] for i in range(4))


SYMBOL = {e_symbol(u): u for u in range(5)}


def profile(a, i):
    """the two clock values of rows 2 i and 2 i + 1"""
    shifted = add(scal(i, ONE), I_)
    return add(a, scal(2 * i * i, ONE)), add(a, scal(2, mul(shifted, shifted)))


def clock_column(horizon, v):
    """rows 2 i and 2 i + 1 for -N-1 <= i <= N+1, negative rows wrapped; base value e(v)"""
    height = 4 * horizon + 6
    col = [ZERO] * height
    for i in range(-horizon - 1, horizon + 2):
        col[(2 * i) % height], col[(2 * i + 1) % height] = profile(e_symbol(v), i)
    return col


def static_column(horizon, u):
    col = [ZERO] * (4 * horizon + 6)
    col[0] = e_symbol(u)
    return col


def columns_for(horizon, psi):
    """columns 0..5 hold the input, columns 6..10 are clocks with base e(0..4) whose row 0 is
    overwritten by e(psi_1), column 11 is zero; the register is row 0 of columns 0..10"""
    cols = [static_column(horizon, u) for u in psi]
    for v in range(5):
        col = clock_column(horizon, v)
        col[0] = e_symbol(psi[0])
        cols.append(col)
    cols.append([ZERO] * (4 * horizon + 6))
    return cols


REGISTER = [(x, 0, lane) for x in range(11) for lane in (0, 1)]


def field_of(cols):
    return {(x, y): [v, v, ZERO, ZERO] for x, col in enumerate(cols) for y, v in enumerate(col)}


def run(cols, ticks):
    """complete tick on the torus len(cols) x height, matching bit starts at 0; returns the field
    after every tick, the number of B events, and whether the four accounts are conserved"""
    nx, ny = len(cols), len(cols[0])
    field = field_of(cols)
    acc0 = accounts(field)
    snaps, p, fired_total = [field], 0, 0
    for _ in range(ticks):
        field, p, fired = tick(field, nx, ny, p)
        fired_total += fired
        snaps.append(field)
    return snaps, fired_total, accounts(field) == acc0


def reader(register):
    """one fixed map of the exact content of the 22 register slots: no horizon, no tick index"""
    if any(register[(x, 0, 0)] != register[(x, 0, 1)] for x in range(11)):
        return None
    try:
        psi = tuple(SYMBOL[register[(x, 0, 0)]] for x in range(6))
    except KeyError:
        return None
    gain = sub(register[(6 + psi[0], 0, 0)], e_symbol(psi[0]))
    k = -gain[0]                              # D I = (-1, -2, 0, -2)
    if k < 0 or gain != scal(k, DI):
        return None
    return k, native_from(0, psi, k)


def register_of(field):
    return {(x, y, lane): field[(x, y)][lane] for x, y, lane in REGISTER}


print("== A. the clock identity on the line ==")
check("J I = 1 and D I = (-1, -2, 0, -2) is not zero", mul(J, I_) == ONE and DI == (-1, -2, 0, -2))
ok_line = True
for v in range(5):
    base = e_symbol(v)
    for i in range(-40, 41):
        a0, b0 = profile(base, i)
        a1, b1 = profile(base, i + 1)
        x0, y0, adm0 = contact(a0, b0)              # rows 2i, 2i+1 at an even tick
        x1, _, adm1 = contact(a1, b1)
        b_new, a_new, adm2 = contact(y0, x1)        # rows 2i+1, 2i+2 at the odd tick
        ok_line &= adm0 and adm1 and adm2
        ok_line &= sub(b_new, b0) == DI and sub(a_new, a1) == DI
check("five symbols, i = -40..40: both matchings are admitted and after two ticks every row has "
      "gained exactly D I (the expressions are quadratic in i, so this covers every i)", ok_line)

print("== B. clock and static columns under the complete tick ==")
ok_clock = ok_static = ok_idle = True
for horizon in (1, 2, 3, 5, 8, 12):
    blank = [ZERO] * (4 * horizon + 6)
    for v in range(5):
        snaps, fired, conserved = run([clock_column(horizon, v), blank], 2 * horizon)
        ok_idle &= fired == 0 and conserved
        for k in range(horizon + 1):
            cell = snaps[2 * k][(0, 0)]
            ok_clock &= cell[0] == cell[1] == add(e_symbol(v), scal(k, DI))
        snaps, fired, conserved = run([static_column(horizon, v), blank], 2 * horizon)
        ok_idle &= fired == 0 and conserved
        ok_static &= all(s == snaps[0] for s in snaps)
check("N = 1, 2, 3, 5, 8, 12, five symbols: row 0 of the clock column holds e(v) + k D I at tick 2k "
      "for 0 <= k <= N on the torus of height 4N+6", ok_clock)
check("the static column never changes: a symbol next to zero is always refused", ok_static)
check("B never fires and Qm, Qr, Qh, Q are conserved in all these runs", ok_idle)

print("== C. the complete torus and the reader ==")
E1, E2 = (1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0)
INPUTS = [(0,) * 6, E1, E2, (1, 1, 0, 0, 0, 0), (2, 0, 4, 1, 3, 3), (4, 4, 4, 4, 4, 4),
          (3, 1, 0, 2, 2, 4), (0, 0, 0, 0, 0, 1), (1, 2, 3, 4, 0, 1), (2, 2, 2, 2, 2, 2),
          (4, 0, 1, 3, 0, 2), (3, 3, 0, 0, 1, 1)]
ok_direct = ok_alone = ok_radiation = ok_outside = ok_sum = True
directly = 0
for horizon in (1, 2, 3):
    blank = [ZERO] * (4 * horizon + 6)
    zero_field = field_of(columns_for(horizon, (0,) * 6))
    for psi in INPUTS:
        cols = columns_for(horizon, psi)
        snaps, fired, conserved = run(cols, 2 * horizon)
        directly += 1
        ok_direct &= fired == 0 and conserved
        for k in range(horizon + 1):
            ok_direct &= reader(register_of(snaps[2 * k])) == (k, native_from(0, psi, k))
        # the radiation rails stay zero, so horizontal contacts join zero to zero
        ok_radiation &= all(cell[2] == ZERO and cell[3] == ZERO for s in snaps for cell in s.values())
        # every column evolves as it does alone
        for x, col in enumerate(cols):
            alone, _, _ = run([col, blank], 2 * horizon)
            ok_alone &= all(snaps[t][(x, y)] == alone[t][(0, y)]
                            for t in range(2 * horizon + 1) for y in range(len(col)))
        # nothing outside the 22 register slots depends on the input
        start = snaps[0]
        differing = {(x, y, lane) for (x, y), cell in start.items() for lane in range(4)
                     if cell[lane] != zero_field[(x, y)][lane]}
        ok_outside &= differing <= set(REGISTER)
        # the accounts of the field are the sums of the accounts of its columns
        total = accounts(start)
        parts = [accounts(field_of([col])) for col in cols]
        ok_sum &= total[3] == sum(part[3] for part in parts)
        for index in range(3):
            acc = ZERO
            for part in parts:
                acc = add(acc, part[index])
            ok_sum &= acc == total[index]
check(f"{directly} complete fields of 12 columns (N = 1, 2, 3; twelve inputs with the merging quadruple "
      "0, e1, e2, e1+e2): the fixed reader returns (k, U^k(0, psi)) at every stride, B never fires, "
      "the accounts are conserved", ok_direct)
check("in these fields CLK and CORR stay zero and every column evolves exactly as it does alone",
      ok_radiation and ok_alone)
check("the prepared fields of two inputs differ only inside the 22 register slots", ok_outside)

ok_all = True
merged = {}
for horizon in (1, 2, 3):
    blank = [ZERO] * (4 * horizon + 6)
    # row 0 of the clock column with base e(v) whose row 0 was overwritten by e(w), at every stride
    row0 = {}
    for v in range(5):
        for w in range(5):
            col = clock_column(horizon, v)
            col[0] = e_symbol(w)
            snaps, fired, _ = run([col, blank], 2 * horizon)
            ok_all &= fired == 0
            row0[(v, w)] = [snaps[2 * k][(0, 0)][0] for k in range(horizon + 1)]
    images = set()
    for psi in product(range(5), repeat=6):
        for k in range(horizon + 1):
            register = {}
            for x in range(6):
                register[(x, 0, 0)] = register[(x, 0, 1)] = e_symbol(psi[x])
            for v in range(5):
                register[(6 + v, 0, 0)] = register[(6 + v, 0, 1)] = row0[(v, psi[0])][k]
            ok_all &= reader(register) == (k, native_from(0, psi, k))
        images.add(native_from(0, psi, 1))
    merged[horizon] = len(images)
check("all 15625 inputs, N = 1, 2, 3, assembled from columns: the reader returns (k, U^k(0, psi)) "
      f"for 0 <= k <= N; the first native step merges the inputs onto {merged[1]} checkpoints",
      ok_all and merged[1] < 15625)

print("== D. accounts, register and growth ==")
ok_equal = True
qm_values = set()
largest = []
for horizon in (1, 2, 3):
    static_acc = [accounts(field_of([static_column(horizon, u)])) for u in range(5)]
    clock_acc = {}
    for v in range(5):
        for w in range(5):
            col = clock_column(horizon, v)
            col[0] = e_symbol(w)
            clock_acc[(v, w)] = accounts(field_of([col]))
    seen_q, seen_qh = set(), set()
    for psi in product(range(5), repeat=6):
        parts = [static_acc[u] for u in psi] + [clock_acc[(v, psi[0])] for v in range(5)]
        qh = qm = ZERO
        for part in parts:
            qm, qh = add(qm, part[0]), add(qh, part[2])
        seen_q.add(sum(part[3] for part in parts))
        seen_qh.add(qh)
        if horizon == 2:
            qm_values.add(qm)
    ok_equal &= len(seen_q) == 1 and len(seen_qh) == 1
    largest.append((horizon, seen_q.pop()))
check("the column accounts add up to the accounts of the complete field (part C)", ok_sum)
check("all 15625 inputs, N = 1, 2, 3: the initial Q and Qh are exactly the same for every input "
      f"(Q = {', '.join(str(value) for _, value in largest)})", ok_equal)
check(f"Qm is not: it takes {len(qm_values)} values over the inputs at N = 2", len(qm_values) > 1)
growth = []
for horizon in (1, 2, 3, 5, 8, 12):
    growth.append(max(abs(c) for v in range(5) for value in clock_column(horizon, v) for c in value))
check(f"the common preparation grows with the horizon: largest coefficient {growth} for "
      "N = 1, 2, 3, 5, 8, 12", all(a < b for a, b in zip(growth, growth[1:])))

print("== E. tape cells whose addresses carry the schedule ==")
N0 = 3
SHEET_TRACE = (4 + 2 * theta(N0 - 1)) % 5     # the reachable sheet at counter 3 has trace 1
BASE = (0, 0, 0, 0, 0, SHEET_TRACE)
PROBES = (BASE,) + tuple(tuple(int(i == k) for i in range(5)) + ((SHEET_TRACE - 1) % 5,)
                         for k in range(5))


def rank_mod5(rows):
    rows, rank = [list(r) for r in rows], 0
    for c in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][c] % 5), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][c], -1, 5)
        rows[rank] = [(value * inverse) % 5 for value in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][c] % 5:
                factor = rows[i][c]
                rows[i] = [(a - factor * b) % 5 for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


check("six probe checkpoints on the sheet of counter 3 are affinely independent",
      all(sum(p) % 5 == SHEET_TRACE for p in PROBES)
      and rank_mod5([[(a - b) % 5 for a, b in zip(p, PROBES[0])] for p in PROBES[1:]]) == 5)

# all tables of images of the six probes under words of the two controls
seen, todo = {PROBES}, [PROBES]
while todo:
    table = todo.pop()
    for bit in (0, 1):
        image = tuple(g((sum(x) + 2 * bit) % 5, x) for x in table)
        if image not in seen:
            seen.add(image)
            todo.append(image)
CATALOGUE = sorted(seen)
check(f"the six probes take {len(CATALOGUE)} tables of images under all words of the two controls",
      len(CATALOGUE) == 20)


def placement(horizon):
    """cell i sits in column i and in the row numbered by the composed map after i + 1 steps of
    the clock from counter 3; this rule does not look at the tape that is written"""
    table, sites = PROBES, []
    for i in range(horizon):
        table = tuple(native_step(N0 + i, x) for x in table)
        sites.append((i, CATALOGUE.index(table)))
    return sites


def prepared(horizon, start):
    """the tape for a starting counter: symbol 1 or 2 for the clock bit, zero everywhere else"""
    return {site: 1 + theta(start + i) for i, site in enumerate(placement(horizon))}


ok_finite = ok_nested = ok_local = ok_decode = True
rows_used = []
for horizon in (1, 2, 3, 8, 25, 64):
    tape, longer = prepared(horizon, N0), prepared(horizon + 1, N0)
    ok_finite &= set(tape.values()) <= {1, 2}
    ok_nested &= all(longer[site] == value for site, value in tape.items()) and len(longer) == len(tape) + 1
    for start in range(3, 60):
        other = prepared(horizon, start)
        changed = {i for (i, row) in tape if tape[(i, row)] != other[(i, row)]}
        ok_local &= set(other) == set(tape)
        ok_local &= changed == {i for i in range(horizon) if theta(N0 + i) != theta(start + i)}
    # the addresses alone give every composed map on the whole sheet
    table = PROBES
    for i, row in sorted(tape):
        table = tuple(native_step(N0 + i, x) for x in table)
        ok_decode &= CATALOGUE[row] == table
    rows_used.append(len({row for _, row in tape}))
check("N = 1, 2, 3, 8, 25, 64: every value of the tape preparation lies in {0, 1, 2}", ok_finite)
check("lengthening the horizon by one adds one cell and changes no other", ok_nested)
check("for starting counters 3..59 the cells are the same and exactly those cells change whose "
      "clock bits change", ok_local)
check(f"yet the row of cell i is the number of the composed map after i + 1 steps "
      f"(rows used: {rows_used})", ok_decode and rows_used[-1] > 1)

ok_affine = True
sheet = [x for x in product(range(5), repeat=6) if sum(x) % 5 == SHEET_TRACE]
for steps in range(1, 9):
    images = [native_from(N0, p, steps) for p in PROBES]
    for x in sheet:
        rebuilt = tuple((images[0][c] + sum(x[k] * (images[k + 1][c] - images[0][c]) for k in range(5))) % 5
                        for c in range(6))
        ok_affine &= rebuilt == native_from(N0, x, steps)
check("a table fixes the composed map on all 3125 checkpoints of the sheet (1 to 8 steps)", ok_affine)

print("== F. two native facts for a test of response ==")
check("counters 3 and 5 have the same previous and current clock bits (1, 0) and the same sheet, "
      "so at horizon 1 they prescribe the same tape and the same checkpoints",
      (theta(2), theta(3)) == (theta(4), theta(5)) == (1, 0)
      and all(native_step(3, x) == native_step(5, x) for x in sheet))
HEAD = (1, 0, 0, 0, 0, 0)
check("counters 3 and 8 have the same previous bit and sheet but different current bits, and the "
      "checkpoint (1,0,0,0,0,0) must go to (0,0,4,0,0,0) and to (1,1,3,4,1,1) respectively",
      theta(2) == theta(7) == 1 and (theta(3), theta(8)) == (0, 1) and sum(HEAD) % 5 == SHEET_TRACE
      and native_step(3, HEAD) == (0, 0, 4, 0, 0, 0) and native_step(8, HEAD) == (1, 1, 3, 4, 1, 1))

print(f"FAILS={FAILS}")
raise SystemExit(FAILS)
