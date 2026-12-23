#!/usr/bin/env python3
"""P-H3-ONE-SEED-MEETING-1. Exact L1 audit, no data files or external modules."""

from functools import lru_cache
from hashlib import sha256
from math import gcd, isqrt
import os
import resource
import sys


def require(ok, *detail):
    if not ok:
        raise ArithmeticError(detail)


# Implementation invariants raise. A scientific miss survives in exact stdout.
misses = {}


def expect(ok, name, *detail):
    if not ok:
        count, witness = misses.get(name, (0, detail))
        misses[name] = count + 1, witness


def memory_check():
    factor = 1 if sys.platform == "darwin" else 1024
    if factor * resource.getrusage(resource.RUSAGE_SELF).ru_maxrss >= 256 * 2**20:
        os._exit(137)


# Coefficients in 1, j, j^2, j^3. No modular reduction of the coefficients.
Z = (0, 0, 0, 0)
U = (1, 0, 0, 0)
j = (0, 1, 0, 0)
rho = (0, 0, 1, 0)
blank = (Z,) * 4


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def times(k, a):
    return tuple(k * x for x in a)


def by_j(v):
    a, b, c, d = v
    return -d, a - d, b - d, c - d


def mul(a, b):
    v = Z
    for k in reversed(b):
        v = add(by_j(v), times(k, a))
    return v


def bar(v):
    a, b, c, d = v
    return a - b, -b, d - b, c - b


def parity(a):
    x, y, z, w = a
    return (x & 1) + 2 * (y & 1) + 4 * (z & 1) + 8 * (w & 1)


def half(v):
    require(parity(v) == 0, "odd half", v)
    return tuple(k // 2 for k in v)


@lru_cache(maxsize=16384)
def h(v):
    return mul(v, bar(v))


@lru_cache(maxsize=16384)
def q(v):
    a = 5 * sum(k * k for k in v) - sum(v)**2
    require(a == 5 * h(v)[0] - sum(h(v)) and a % 2 == 0, "trace", v)
    require(a > 0 or v == Z, "positivity", v)
    return a // 2


J = add(U, rho)
I = times(-1, add(j, rho))
T = h(J)
K = sub(U, rho)
E = sub(U, mul(rho, rho))
D = mul(rho, E)
V = mul(add(U, J), E)
M = times(2, mul(J, E))
R = times(2, E)


@lru_cache(maxsize=32768)
def contact(a, b, inverse=False):
    if parity(a) != parity(b):
        return a, b
    d = half(sub(a, b))
    rotated = by_j(by_j(d))
    if inverse:
        rotated = by_j(rotated)
    change = sub(rotated, d)
    return add(a, change), sub(b, change)


@lru_cache(maxsize=32768)
def checked_pair(a, b):
    x, y = contact(a, b)
    require(contact(x, y, True) == (a, b), "inverse C", a, b)
    require((parity(a) == parity(b)) == (parity(x) == parity(y)), "C parity")
    require(add(x, y) == add(a, b) and add(h(x), h(y)) == add(h(a), h(b)), "C")
    require(q(x) + q(y) == q(a) + q(b), "C account")
    return x, y


@lru_cache(maxsize=16384)
def scatter(cell):
    a, b, c, d = cell
    if parity(a) != parity(b) or parity(c) != parity(d):
        return cell, 0
    m, f = half(sub(a, b)), half(sub(c, d))
    if m != Z and h(f) == mul(T, h(m)):
        u, v, tag = mul(J, m), mul(I, f), 1
    elif f != Z and h(m) == mul(T, h(f)):
        u, v, tag = mul(I, m), mul(J, f), 2
    else:
        return cell, 0
    cm, cf = half(add(a, b)), half(add(c, d))
    return (add(cm, u), sub(cm, u), add(cf, v), sub(cf, v)), tag


@lru_cache(maxsize=16384)
def checked_site(cell):
    out, tag = scatter(cell)
    require(bool(tag) == (cell != out), "B activity")
    require(scatter(out) == (cell, 3 - tag if tag else 0), "inverse B")
    return out, tag


def accounts(board):
    matter = radiation = hermitian = Z
    cost = 0
    for words in board:
        if words == blank:
            continue
        a, b, c, d = words
        matter = add(matter, add(a, b))
        radiation = add(radiation, add(c, d))
        hermitian = add(hermitian, add(add(h(a), h(b)), add(h(c), h(d))))
        cost += q(a) + q(b) + q(c) + q(d)
    require(2 * cost == 5 * hermitian[0] - sum(hermitian), "global trace")
    return matter, radiation, hermitian, cost


def algebra():
    delta = add(U, times(2, add(j, bar(j))))
    require(mul(J, I) == U and mul(T, h(I)) == U, "units")
    require(mul(delta, delta) == times(5, U), "delta")
    require(mul(K, K) == mul(delta, add(U, bar(j))), "ideal")
    require(mul(h(add(U, bar(j))), T) == U, "unit at the ideal")
    require(D == sub(rho, j) and q(D) == 5 and q(V) == 25, "record")
    expect(checked_site((M, Z, R, Z)) == ((V, D, V, times(-1, D)), 2), "write")
    print("algebra OK", "K", K, "D", D, "V", V, "M", M, "R", R)


def free(height, initial, period, radius):
    """First return of one rail with bit. Keep only even, nonzero norm profiles."""
    start = [times(initial, U)] + [Z] * (height - 1)
    line = start.copy()
    catalog = [set() for _ in range(2 * height)]
    far = 0
    for tick in range(1, period + 1):
        for i in range((tick - 1) % 2, height, 2):
            k = (i + 1) % height
            line[i], line[k] = checked_pair(line[i], line[k])
        for i, a in enumerate(line):
            if a != Z:
                far = max(far, min(i, height - i))
                if not parity(a):
                    catalog[2 * i + tick % 2].add(h(a))
        expect((tick % 2 == 0 and line == start) == (tick == period),
                "free return", height, initial, tick)
        if tick % 1024 == 0:
            memory_check()
    expect(far <= radius, "support", height, initial, far)
    return catalog, far


def odd_square_ratio(a, b):
    """Return coprime odd (m,n) with a/b=(m/n)^2, or None."""
    k = next(i for i, w in enumerate(b) if w)
    if a[k] * b[k] <= 0:
        return None
    d = gcd(a[k], b[k])
    u, v = abs(a[k]) // d, abs(b[k]) // d
    if not (u % 2 and v % 2 and times(v, a) == times(u, b)):
        return None
    m, n = isqrt(u), isqrt(v)
    return (m, n) if (m*m, n*n) == (u, v) else None


def free_gate(height, pa, pb):
    require(gcd(pa, pb) == 2, "CRT", height)
    m, rm = free(height, 16, pa, 4)
    r, rr = free(height, 8, pb, 3)
    ratios = set()
    tested = 0
    for left, right in zip(m, r):
        for a in sorted(left):
            for b in sorted(right):
                tested += 1
                # (v/u)^2 h(CLK) = T h(r0) in B1, h(r0)/T in B2.
                for t in (T, h(I)):
                    pair = odd_square_ratio(mul(t, a), b)
                    if pair is not None:
                        ratios.add(pair)
    expect(ratios == {(1, 1)}, "admissible ratios", height, ratios)
    print("free", height, "periods", pa, pb, "radii", rm, rr,
          "norm pairs", tested, "abs(v/u)", sorted(ratios))
    memory_check()


@lru_cache(maxsize=32)
def edges(nx, ny, bit):
    pairs = []
    for x in range(nx):
        for y in range(bit, ny, 2):
            for rail in range(3):
                pairs.append((x * ny + y, x * ny + (y + 1) % ny, rail))
    for x in range(bit, nx, 2):
        for y in range(ny):
            pairs.append((x * ny + y, (x + 1) % nx * ny + y, 3))
    require(sorted(4 * i + rail for a, b, rail in pairs for i in (a, b))
            == list(range(4 * nx * ny)), "disjoint coverage")
    return pairs


def transport(board, bonds, inverse=False):
    op = checked_pair if not inverse else lambda a, b: contact(a, b, True)
    slots = [list(c) for c in board]
    for a, b, r in bonds:
        slots[a][r], slots[b][r] = op(board[a][r], board[b][r])
    return tuple(map(tuple, slots))


def sweep(mid, omitted):
    array = []
    events = []
    for i, cell in enumerate(mid):
        out, tag = checked_site(cell)
        if i == omitted:
            out, tag = cell, 0
        if tag:
            events.append((i, tag))
        array.append(out)
    return tuple(array), tuple(events)


def tick(board, p, nx, ny, funds, omit=None):
    if omit is not None:
        require(0 <= omit < len(board), "omission address")
    bonds = edges(nx, ny, p)
    mid = transport(board, bonds)
    if omit is not None:
        expect(scatter(mid[omit])[1] != 0, "omitted B must actually fire", omit, mid[omit])
    out, events = sweep(mid, omit)
    require(funds == accounts(mid) == accounts(out), "accounts")
    qbit = 1 - p
    undo_b, undo_events = sweep(out, omit)
    require(undo_b == mid and tuple((i, 3-k) for i, k in events) == undo_events,
            "B round trip")
    prev_bit = 1 - qbit
    require(prev_bit == p and transport(undo_b, edges(nx, ny, prev_bit), True) == board,
            "full inverse")
    return mid, out, events, qbit


def seed(nx, ny, u, v):
    board = ((times(16*u, U), Z, times(8*v, U), Z),) + (blank,) * (nx * ny - 1)
    funds = (times(16*u, U), times(8*v, U), times(256*u*u + 64*v*v, U),
             512*u*u + 128*v*v)
    require(accounts(board) == funds, "funding")
    return board, funds


def short_rings():
    for height in (2, 4):
        board, funds = seed(2, height, 1, 1)
        start, bit = board, 0
        for t in range(1, 11):
            edges_now = edges(2, height, bit)
            for i, k, rail in edges_now:
                expect(parity(board[i][rail]) == parity(board[k][rail]), "short guard")
            mid, board, events, bit = tick(board, bit, 2, height, funds)
            expect(not events and mid == board, "short B")
            expect(all(a == times(2, c) and b == d == Z for a,b,c,d in board),
                    "short proportionality")
            expect((board == start and bit == 0) == (t == 10), "short period")
        print("short", height, "cuts checked", t)


def first_gate():
    tests = 0
    inputs = ((1,1), (1,-1), (-1,1), (-1,-1), (9,9), (3,-3),
              (1,3), (3,1), (0,1), (1,0))
    for ny in (6, 8, 10, 12, 16):
        for p0 in (0, 1):
            site = 1 if p0 == 0 else ny-1
            for u, v in inputs:
                board, funds = seed(4, ny, u, v)
                bit = p0
                for t in range(1, 12):
                    mid, board, ev, bit = tick(board, bit, 4, ny, funds)
                    if t == 1:
                        expect(mid[site] == (times(8*u,K), Z, times(4*v,K), Z),
                                "joint receipt")
                    if t == 11:
                        expect(mid[site] == (times(u,M), Z, times(v,R), Z),
                                "incident pair", ny, p0, u, v, mid[site])
                    if t == 11 and abs(u) == abs(v) and u:
                        expect(ev == ((site,2),), "first B", ny, p0, ev)
                        expect(board[site] == (times(u,V), times(u,D),
                                                times(v,V), times(-v,D)),
                                "oriented write", ny, p0, u, v, board[site])
                    else:
                        expect(not ev, "early or unwanted B", ny, p0, u, v, t)
                tests += 1
        memory_check()
    print("first-event panels", tests)


def observed(board):
    return tuple((a, c, add(b,d), tuple(map(h, (a,b,c,d))),
                  tuple(map(q, (a,b,c,d))), tuple(map(parity, (a,b,c,d))))
                 for a,b,c,d in board)


def projection():
    # Two separate initial states. No edit to the one-seed trajectory.
    a = (V,D,V,times(-1,D))
    b = (V,times(-1,D),V,D)
    x = (a, blank, blank, b)
    y = (b, blank, blank, a)
    expect(x != y and observed(x) == observed(y), "equal readings")
    expect(accounts(x) == accounts(y) and accounts(x)[3] == 120, "two witnesses")
    for p in (0,1):
        cx, bx, ex, _ = tick(x,p,2,2,accounts(x))
        cy, by, ey, _ = tick(y,p,2,2,accounts(y))
        expect((cx, cy) == (x,y), "blocked neighbours")
        expect(ex == ((0,1),(3,2)) and ey == ((0,2),(3,1)), "swapped branches")
        expect(bx[0] == by[3] == (M,Z,R,Z) and by[0] == bx[3] == (R,Z,M,Z),
                "different successors")
        expect(observed(bx) != observed(by), "no descended step")
    print("projection, Q", accounts(x)[3], "bits checked", 2)


def positions(board, nx, ny, scale=1):
    """Signed coordinates. Retain every nonzero cell, including all its words."""
    out = {}
    for i, cell in enumerate(board):
        if cell == blank:
            continue
        x, y = divmod(i, ny)
        if 2*x >= nx:
            x -= nx
        if 2*y >= ny:
            y -= ny
        expect(x == 0 or cell[:3] == (Z,Z,Z), "off-column support")
        out[x,y] = cell if scale == 1 else tuple(times(scale,w) for w in cell)
    return out


def marked(events, ny):
    return tuple((i//ny, i%ny, b) for i,b in events)


def trace_digest(log, t, bit, mid, out, ev):
    # All words in fixed order. The initial board is determined by the header.
    log.update((repr((t,bit,mid,out,ev))+"\n").encode("ascii"))


def native():
    ny = 12
    a, af = seed(4, ny, 9, 9)
    b, bf = seed(12, ny, 1, 1)
    la, lb = sha256(), sha256()
    p = 0
    first = {}
    first_side = {}
    total = 0
    target = ((18,0,18,9),(9,18,0,18))
    for t in range(1,3132):
        ca, a, ea, pa = tick(a,p,4,ny,af)
        cb, b, eb, pb = tick(b,p,12,ny,bf)
        expect(pa == pb == t % 2, "bit")
        p = pa
        trace_digest(la,t,p,ca,a,ea)
        trace_digest(lb,t,p,cb,b,eb)
        expect(marked(ea,ny) == marked(eb,ny), "B locations", t)
        for small, big in ((ca,cb),(a,b)):
            view = positions(small,4,ny)
            expect(view == positions(big,12,ny,9), "support comparison", t)
            expect(all(abs(x)+abs(y) <= 5 for x,y in view), "radius", t)
            for x,y in view:
                if x:
                    first_side.setdefault(x,(t,y))
        for i,k in ea:
            total += 1
            first.setdefault(i,(t,k))
        if t in (11, 12, 217, 290, 917, 925, 926, 3112, 3113, 3122):
            site = {11:1, 12:1, 290:2, 3112:0, 3113:ny, 3122:3*ny}.get(t, ny-1)
            print("native", t, "events", marked(ea,ny), "site", divmod(site,ny),
                  "post-C", ca[site], "post-B", a[site])
        if t == 11:
            expect(a[1][1::2] == (times(9,D),times(-9,D)), "balanced")
        if t == 12 or t == 926:
            i = 1 if t == 12 else ny-1
            expect(a[i][1::2] == (Z,Z), "release", t)
        if 917 <= t <= 925:
            left, right = a[ny-1][1::2]
            expect((left,right) == target and right == times(-1,mul(rho,left)),
                    "held words", t)
            expect(q(left) == q(right) == 810, "held costs")
        if t == 3112:
            expect(cb[0][3] == Z and b[0][3] == times(2,rho), "source B to CORR")
        if t == 3113:
            expect((cb[0][3], cb[ny][3]) == (mul(J,rho), mul(K,rho)), "outgoing C")
            expect(q(cb[ny][3]) == 5 and b[ny] == cb[ny], "received transfer")
        if t % 64 == 0:
            memory_check()
    expect(min(first.values(), default=None) == (11,2) and first.get(1) == (11,2),
           "native first", first)
    expect(tuple(first.get(i,(None,))[0] for i in (ny-1,2,0)) == (217,290,3112),
            "further sites", first)
    expect(total == 139, "native B count", total)
    expect(first_side == {1:(3113,0), -1:(3122,0)}, "transverse", first_side)
    print("native 4x12", af, "ticks 3131 active B", total, "first", sorted(first.items()))
    print("hold target 917..925", target, "q=810+810", "release target 926")
    print("transverse", sorted(first_side.items()), "unit receiver target", mul(K,rho), "q=5")
    print("native sha256 4x12",la.hexdigest(),"12x12",lb.hexdigest())


def controls():
    for when, site, stop, prediction in ((11,1,3600,361), (917,11,3600,3435),
                                         (3112,0,3113,None)):
        x, funds = seed(4,12,9,9)
        p = 0
        first = None
        log = sha256()
        for t in range(1,stop+1):
            mid,x,ev,p = tick(x,p,4,12,funds,site if t == when else None)
            if t == when:
                print("omitted", t, "site", divmod(site,12), "B", scatter(mid[site])[1])
            trace_digest(log,t,p,mid,x,ev)
            for cut in (mid,x):
                view = positions(cut,4,12)
                if first is None and any(i for i,_ in view):
                    first = t
            if t % 64 == 0:
                memory_check()
        expect(first == prediction, "omission", when, first)
        print("altered", when, "stop", stop, "first transverse", first, log.hexdigest())


def main():
    memory_check()
    algebra()
    projection()
    short_rings()
    first_gate()
    memory_check()
    for args in ((8,5458,338), (16,5458,338), (6,426578,11858)):
        free_gate(*args)
    native()
    controls()
    memory_check()
    for name in sorted(misses):
        count, witness = misses[name]
        print("FALSIFIED", name, "count", count, "first", witness)
    print("P-H3-ONE-SEED-MEETING-1", "REJECT" if misses else "PASS")


if __name__ == "__main__":
    main()
