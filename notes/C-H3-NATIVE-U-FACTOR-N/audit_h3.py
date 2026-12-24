#!/usr/bin/env python3
"""Exact audit of the H3-side facts used by the H3 -> U factor question.

NON-CANONICAL. Standard library only, exact integer arithmetic.
Each check prints PASS or FAIL; the exit code is the number of failures.

The complete H3 law is re-implemented from canon/CANON.md 18578-18606
(Public Canon v119).  Ring elements are integer 4-tuples in the basis
1, rho, rho^2, rho^3 of O = Z[rho], rho a primitive fifth root of unity
(rho = j^2 in the Canon's notation, so J = 1 + rho, I = J^-1 = -rho - rho^3).

Checked here:
  A  the re-implementation agrees with the executable kernel
     probes/P-H3-THIRD-CELL-1/kernel.py on random complete states of 8-wide
     tori (skipped with a notice if that file is absent);
  B  one tick conserves Qm, Qr, Qh and Q and has the stated inverse;
  C  modulo lambda (rho -> 1): the C stage is the identity on every residue;
     an active B branch fixes both centres and multiplies the residues of the
     two half-differences by 2 and 3 (branch 1) or 3 and 2 (branch 2); every
     active site satisfies f0^2 + d0^2 = 0;
  D  an admitted C pair consumes one 2-adic digit: the output modulo 2^k is
     determined by the input modulo 2^(k+1) and not by the input modulo 2^k;
     for an active B branch an explicit pair of sites shows that the input
     modulo 2^k does not determine the output modulo 2^k;
  E  the one-tick equality detector: with d = phi (a0 + rho), f = a + rho at
     one parity-isolated site, branch 1 fires exactly at a = a0 for
     -20 <= a <= 20, the rest of the word does not depend on a, and the fired
     site returns by branch 2 on the next tick (period two);
  F  a two-tick word, common to all data, that exchanges the residues
     r0 <-> r2 and CLK <-> CORR of one site (negation for vanishing centres);
  G  a one-tick word, common to all data, that translates the residues of one
     site by a constant fixed by the stock.
"""
import importlib.util
import os
import random

FAILS = 0


def check(name, ok):
    global FAILS
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAILS += 1


# ---- O = Z[rho], rho^4 = -1 - rho - rho^2 - rho^3 ---------------------------
ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)


def red(c):
    c = list(c) + [0] * (9 - len(c))
    for k in range(8, 4, -1):          # rho^5 = 1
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


def q(a):                               # Tr(h(a))/2 = (5 sum a_i^2 - (sum a_i)^2)/2
    return (5 * sum(x * x for x in a) - sum(a) ** 2) // 2


def even(a):
    return all(x % 2 == 0 for x in a)


def half(a):
    return tuple(x // 2 for x in a)


def res(a):                             # residue modulo lambda: rho -> 1
    return sum(a) % 5


RHO = (0, 1, 0, 0)
RHO_INV = red((0, 0, 0, 0, 1))
J = add(ONE, RHO)
I = scal(-1, add(RHO, (0, 0, 0, 1)))    # -rho - rho^3
PHI = scal(-1, add(RHO, RHO_INV))       # -(rho + rho^-1), a real unit
T = h(J)

check("J I = 1, phi^2 = phi + 1, T = h(J) = 2 - phi, T h(phi) = 1, T^2 != 1",
      mul(J, I) == ONE and mul(PHI, PHI) == add(PHI, ONE) and T == sub(scal(2, ONE), PHI)
      and mul(T, h(PHI)) == ONE and mul(T, T) != ONE)


# ---- the complete law -------------------------------------------------------
# state: dict (x, y) -> [r0, r2, CLK, CORR]; matching bit p
def contact(a, b, unit):
    delta = sub(a, b)
    if not even(delta):
        return a, b, False
    mid, dif = half(add(a, b)), mul(unit, half(delta))
    return add(mid, dif), sub(mid, dif), True


def c_stage(field, nx, ny, p, unit=RHO):
    out = {s: list(v) for s, v in field.items()}
    adm = []
    for x in range(nx):                               # rails r0, r2, CLK run vertically
        for k in range(ny // 2):
            y0, y1 = (p + 2 * k) % ny, (p + 2 * k + 1) % ny
            for lane in range(3):
                a, b, ok = contact(field[(x, y0)][lane], field[(x, y1)][lane], unit)
                out[(x, y0)][lane], out[(x, y1)][lane] = a, b
                adm.append(ok)
    for y in range(ny):                               # CORR runs horizontally
        for k in range(nx // 2):
            x0, x1 = (p + 2 * k) % nx, (p + 2 * k + 1) % nx
            a, b, ok = contact(field[(x0, y)][3], field[(x1, y)][3], unit)
            out[(x0, y)][3], out[(x1, y)][3] = a, b
            adm.append(ok)
    return out, tuple(adm)


def b_site(cell):
    r0, r2, clk, corr = cell
    if not even(sub(r0, r2)) or not even(sub(clk, corr)):
        return list(cell), 0
    d, f = half(sub(r0, r2)), half(sub(clk, corr))
    mc, fc = half(add(r0, r2)), half(add(clk, corr))
    if d != ZERO and h(f) == mul(T, h(d)):
        d, f, tag = mul(J, d), mul(I, f), 1
    elif f != ZERO and h(d) == mul(T, h(f)):
        d, f, tag = mul(I, d), mul(J, f), 2
    else:
        return list(cell), 0
    return [add(mc, d), sub(mc, d), add(fc, f), sub(fc, f)], tag


def b_stage(field):
    out, tags = {}, []
    for s in sorted(field):
        out[s], tag = b_site(field[s])
        tags.append(tag)
    return out, tuple(tags)


def tick(field, nx, ny, p):
    mid, adm = c_stage(field, nx, ny, p)
    out, tags = b_stage(mid)
    return out, 1 - p, (adm, tags), mid


def untick(field, nx, ny, p_new):
    mid, _ = b_stage(field)                           # B is an involution
    out, _ = c_stage(mid, nx, ny, 1 - p_new, RHO_INV)
    return out, 1 - p_new


def accounts(field):
    qm = qr = qh = ZERO
    for cell in field.values():
        qm = add(qm, add(cell[0], cell[1]))
        qr = add(qr, add(cell[2], cell[3]))
        for v in cell:
            qh = add(qh, h(v))
    return qm, qr, qh, sum(q(v) for cell in field.values() for v in cell)


rng = random.Random(20261208)


def rand_elt(bound, step=1):
    return tuple(step * rng.randint(-bound, bound) for _ in range(4))


def random_field(nx, ny, plant=True):
    """Random complete state; resonant cells are planted in the post-C field and pulled back."""
    p = rng.randint(0, 1)
    post = {(x, y): [rand_elt(3, rng.choice((1, 2))) for _ in range(4)] for x in range(nx) for y in range(ny)}
    if plant:
        for s in post:
            roll = rng.random()
            if roll < 0.35:
                d = rand_elt(2)
                u = rng.choice((ONE, RHO, scal(-1, ONE), RHO_INV))
                mc, fc = rand_elt(2), rand_elt(2)
                if roll < 0.18 and d != ZERO:         # branch 1: f = unit * J * d
                    f = mul(u, mul(J, d))
                else:                                 # branch 2: d = unit * J * f
                    f = d
                    d = mul(u, mul(J, f))
                post[s] = [add(mc, d), sub(mc, d), add(fc, f), sub(fc, f)]
    pre, _ = c_stage(post, nx, ny, p, RHO_INV)        # inverse C stage at the same matching
    return pre, p


print("== A. agreement with the executable kernel ==")
KERNEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "probes",
                      "P-H3-THIRD-CELL-1", "kernel.py")
for cand in (KERNEL, os.path.join(os.getcwd(), "probes", "P-H3-THIRD-CELL-1", "kernel.py")):
    if os.path.isfile(cand):
        KERNEL = cand
        break
if os.path.isfile(KERNEL):
    spec = importlib.util.spec_from_file_location("h3_kernel", KERNEL)
    kernel = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(kernel)

    def to_kernel(field, height):
        return tuple(tuple(v + (0,) for v in field[(x, y)]) for x in range(8) for y in range(height))

    bad = events = 0
    for trial in range(120):
        height = rng.choice((2, 4, 6))
        field, p = random_field(8, height)
        mine, _, (adm, tags), _ = tick(field, 8, height, p)
        theirs, their_tags = kernel.scatter_field(kernel.transport(to_kernel(field, height), height, p))
        events += sum(1 for t in tags if t)
        if tuple(map(tuple, theirs)) != to_kernel(mine, height) or tuple(their_tags) != tuple(
                tags[i] for i in range(len(tags))):
            bad += 1
    check(f"120 random ticks on 8 x 2, 8 x 4, 8 x 6 tori equal the kernel's transport and scatter "
          f"({events} active B sites)", bad == 0 and events > 100)
else:
    print("NOTE kernel file not found; part A skipped")

print("== B. conservation and inverse ==")
bad_acc = bad_inv = 0
count = {"adm": 0, "ref": 0, 1: 0, 2: 0}
samples = []
for trial in range(400):
    nx, ny = rng.choice(((2, 2), (4, 2), (2, 4), (4, 4), (6, 2)))
    field, p = random_field(nx, ny)
    out, p2, (adm, tags), mid = tick(field, nx, ny, p)
    if accounts(field) != accounts(mid) or accounts(mid) != accounts(out):
        bad_acc += 1
    back, p0 = untick(out, nx, ny, p2)
    if back != field or p0 != p:
        bad_inv += 1
    count["adm"] += sum(adm)
    count["ref"] += len(adm) - sum(adm)
    for t in tags:
        if t:
            count[t] += 1
    samples.append((field, mid, out, nx, ny, tags))
check(f"Qm, Qr, Qh, Q conserved by the C stage and by the whole tick on 400 random states "
      f"(C admitted {count['adm']}, refused {count['ref']}; B branch 1 {count[1]}, branch 2 {count[2]})",
      bad_acc == 0 and count[1] > 50 and count[2] > 50 and count["adm"] > 200)
check("the inverse tick (B, then C with rho^-1 at the recovered bit) restores every state", bad_inv == 0)

print("== C. residues modulo lambda ==")
bad_c = bad_b = bad_n = active = 0
for field, mid, out, nx, ny, tags in samples:
    for s in field:
        if [res(v) for v in field[s]] != [res(v) for v in mid[s]]:
            bad_c += 1
    for i, s in enumerate(sorted(mid)):
        r0, r2, clk, corr = mid[s]
        if tags[i] == 0:
            continue
        active += 1
        d, f = half(sub(r0, r2)), half(sub(clk, corr))
        o0, o2, oclk, ocorr = out[s]
        d2, f2 = half(sub(o0, o2)), half(sub(oclk, ocorr))
        mult = (2, 3) if tags[i] == 1 else (3, 2)
        if (res(d2), res(f2)) != ((mult[0] * res(d)) % 5, (mult[1] * res(f)) % 5):
            bad_b += 1
        if add(r0, r2) != add(o0, o2) or add(clk, corr) != add(oclk, ocorr):
            bad_b += 1
        if (res(f) ** 2 + res(d) ** 2) % 5:
            bad_n += 1
check("the C stage leaves every residue modulo lambda unchanged (admitted or refused)", bad_c == 0)
check(f"an active B branch fixes the centres and multiplies the residues of (d, f) by (2, 3) or (3, 2) "
      f"({active} active sites)", bad_b == 0 and active > 100)
check("every active site has f0^2 + d0^2 = 0 modulo 5", bad_n == 0)

print("== D. one 2-adic digit per admitted or active step ==")
bad_keep = bad_move = tests = 0
for trial in range(2000):
    k = rng.randint(1, 5)
    a = rand_elt(40)
    b = add(a, scal(2, rand_elt(20)))                 # admitted pair
    u = rand_elt(3)
    if all(x % 2 == 0 for x in u):
        u = add(u, ONE)
    x1, y1, ok = contact(a, b, RHO)
    x2, _, ok2 = contact(add(a, scal(2 ** (k + 1), u)), b, RHO)
    x3, _, ok3 = contact(add(a, scal(2 ** k, u)), b, RHO)
    tests += 1
    if not (ok and ok2 and ok3):
        bad_keep += 1
        continue
    if any((p_ - q_) % (2 ** k) for p_, q_ in zip(x1, x2)):
        bad_keep += 1                                 # input fixed mod 2^(k+1) must fix output mod 2^k
    if not any((p_ - q_) % (2 ** k) for p_, q_ in zip(x1, x3)):
        bad_move += 1                                 # a change at digit k must be visible at digit k-1
check(f"admitted C: output mod 2^k is fixed by the input mod 2^(k+1) and moved by a change at digit k "
      f"({tests} cases, k = 1..5)", bad_keep == 0 and bad_move == 0)
# active B, branch 1: the sites (mc, fc, d, f) = (0, 0, 1, J) and (t, J t, 1 + t, J (1 + t)) with t = 2^(k-1)
# both fire branch 1, their four rail values agree modulo 2^k, and their outputs differ modulo 2^k
ok_b_digit = True
for k in range(1, 9):
    t = scal(2 ** (k - 1), ONE)
    first = [ONE, scal(-1, ONE), J, scal(-1, J)]
    d2, f2 = add(ONE, t), mul(J, add(ONE, t))
    second = [add(t, d2), sub(t, d2), add(mul(J, t), f2), sub(mul(J, t), f2)]
    out1, tag1 = b_site(first)
    out2, tag2 = b_site(second)
    same_in = all((x - y) % 2 ** k == 0 for a_, b_ in zip(first, second) for x, y in zip(a_, b_))
    diff_out = any((x - y) % 2 ** k for a_, b_ in zip(out1, out2) for x, y in zip(a_, b_))
    ok_b_digit &= tag1 == tag2 == 1 and same_in and diff_out
check("active B (branch 1), k = 1..8: two sites with equal rails modulo 2^k fire the same branch and "
      "differ in their outputs modulo 2^k", ok_b_digit)

print("== E. one-tick equality detector ==")


def detector_field(nx, ny, a0, a):
    field = {(x, y): [ZERO, ZERO, ZERO, ZERO] for x in range(nx) for y in range(ny)}
    d = mul(PHI, add(scal(a0, ONE), RHO))
    f = add(scal(a, ONE), RHO)
    field[(0, 0)] = [d, scal(-1, d), f, scal(-1, f)]
    return field


for (nx, ny) in ((2, 2), (8, 2)):
    for a0 in (5, -3):
        fired, words = [], set()
        toggles = True
        for a in range(-20, 21):
            field = detector_field(nx, ny, a0, a)
            out, p2, (adm, tags), _ = tick(field, nx, ny, 0)
            site = sorted(field).index((0, 0))
            if tags[site] == 1:
                fired.append(a)
                out2, p3, (adm2, tags2), _ = tick(out, nx, ny, p2)
                toggles &= tags2[site] == 2 and out2 == field
            words.add((adm, tuple(t for i, t in enumerate(tags) if i != site)))
        check(f"{nx} x {ny}, a0 = {a0}: branch 1 fires exactly at a = {fired}; the word off the control "
              f"site takes {len(words)} value; the fired site returns by branch 2 on the next tick",
              fired == [a0] and len(words) == 1 and toggles)

print("== F. data-uniform negation and double transposition of residues (two ticks, 2 x 2 torus) ==")
KAPPA = (-1, -1, -2, 0)                 # 1 + 2j + j^2 + 2j^3 written in the basis 1, rho, rho^2, rho^3
check("(1 - rho) kappa = -2 I - J^2", mul(sub(ONE, RHO), KAPPA) == sub(scal(-2, I), mul(J, J)))
words, ok_tags, ok_swap, ok_exact, cases = set(), True, True, True, 0
for w in range(5):
    v = (2 + 64 * w, 0, 0, 0)           # the datum; its residue runs over F_5 with w
    for c1 in range(5):
        for c2 in range(5):
            mc, fc = (64 * c1, 0, 0, 0), (64 * c2, 0, 0, 0)      # even centres with all residues
            dn = mul(KAPPA, v)                                  # neighbour half-difference
            f = mul(J, v)
            mn = tuple(x % 2 for x in sub(v, dn))               # neighbour centre: admission parity
            post = {(0, 0): [add(mc, v), sub(mc, v), add(fc, f), sub(fc, f)]}
            clk1 = add(post[(0, 0)][2], ONE)
            post[(0, 1)] = [add(mn, dn), sub(mn, dn), clk1, add(clk1, ONE)]
            post[(1, 0)] = [ZERO, ZERO, ZERO, add(post[(0, 0)][3], ONE)]
            post[(1, 1)] = [ZERO, ZERO, ZERO, add(post[(0, 1)][3], ONE)]
            start, _ = c_stage(post, 2, 2, 0, RHO_INV)          # genuine initial state: C(start) = post
            before = [res(x) for x in start[(0, 0)]]
            st, p_, hist = start, 0, []
            for _ in range(2):
                st, p_, word, _ = tick(st, 2, 2, p_)
                hist.append(word)
            site = sorted(st).index((0, 0))
            ok_tags &= [wd[1][site] for wd in hist] == [1, 1]
            after = [res(x) for x in st[(0, 0)]]
            ok_swap &= after == [before[1], before[0], before[3], before[2]]
            d_end = half(sub(st[(0, 0)][0], st[(0, 0)][1]))
            ok_exact &= d_end == scal(-1, v)
            words.add(tuple(hist))
            cases += 1
check(f"{cases} cases (5 data residues x 25 centre residues): branch 1 fires at the site on both ticks",
      ok_tags)
check(f"one common word for all {cases} cases", len(words) == 1)
check("the residues of the site are exchanged r0 <-> r2 and CLK <-> CORR (negation when the centres vanish); "
      "the half-difference d is negated exactly", ok_swap and ok_exact)

print("== G. data-uniform translation of residues by stock (one tick, 2 x 2 torus) ==")
dstock = (2, 0, 0, 0)
fstock = mul(J, dstock)
words, ok, cases = set(), True, 0
for c1 in range(5):
    for c2 in range(5):
        mc, fc = (4 + 64 * c1, 0, 0, 0), (4 + 64 * c2, 0, 0, 0)  # the data sit in the centres
        cell = [add(mc, dstock), sub(mc, dstock), add(fc, fstock), sub(fc, fstock)]
        field = {(0, 0): cell,
                 (0, 1): [add(cell[0], ONE), add(cell[1], ONE), add(cell[2], ONE), ZERO],
                 (1, 0): [ZERO, ZERO, ZERO, add(cell[3], ONE)],
                 (1, 1): [ZERO, ZERO, ZERO, ONE]}
        before = [res(x) for x in field[(0, 0)]]
        out, p_, word, _ = tick(field, 2, 2, 0)
        after = [res(x) for x in out[(0, 0)]]
        d0, f0 = res(dstock), res(fstock)
        expect = [(before[0] + d0) % 5, (before[1] - d0) % 5, (before[2] + 2 * f0) % 5, (before[3] - 2 * f0) % 5]
        ok &= word[1][sorted(out).index((0, 0))] == 1 and after == expect
        words.add(word)
        cases += 1
check(f"{cases} data residue pairs in the centres: branch 1 fires for all with one common word and "
      f"translates (r0, r2, CLK, CORR) by (d0, -d0, 2 f0, -2 f0), d0 = {res(dstock)}, f0 = {res(fstock)}",
      ok and len(words) == 1)

print(f"FAILS={FAILS}")
raise SystemExit(FAILS)
