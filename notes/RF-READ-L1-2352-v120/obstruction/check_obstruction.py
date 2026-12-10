#!/usr/bin/env python3
"""Independent integer audit of scoped obstructions for TWIST-J #2352.

NON-CANONICAL, v120 research. No imports from the upstream implementation.
Arithmetic is Z[r]/(1+r+r^2+r^3+r^4), r=rho=j^2.
"""

import hashlib
import json

Z = (0, 0, 0, 0)
O = (1, 0, 0, 0)
R = (0, 1, 0, 0)
J = (1, 1, 0, 0)
I = (0, -1, 0, -1)
NX, NY = 4, 2


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b))


def minus(a):
    return tuple(-x for x in a)


def diff(a, b):
    return plus(a, minus(b))


def times(a, b):
    c = [0] * 5
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[(i + j) % 5] += x * y
    return tuple(x - c[4] for x in c[:4])


def power(a, n):
    result = O
    for _ in range(n):
        result = times(result, a)
    return result


def star(a):
    c = [0] * 5
    for i, x in enumerate(a):
        c[-i % 5] += x
    return tuple(x - c[4] for x in c[:4])


def herm(a):
    return times(a, star(a))


def charge(a):
    n = 5 * sum(x * x for x in a) - sum(a) ** 2
    assert n % 2 == 0
    return n // 2


def twice(a):
    return plus(a, a)


def is_even(a):
    return all(x % 2 == 0 for x in a)


def half(a):
    assert is_even(a)
    return tuple(x // 2 for x in a)


def contact(a, b, inverse=False):
    if not is_even(diff(a, b)):
        return a, b
    center = half(plus(a, b))
    gap = times(star(R) if inverse else R, half(diff(a, b)))
    return plus(center, gap), diff(center, gap)


def collide(cell):
    a, b, c, e = cell
    if not is_even(diff(a, b)) or not is_even(diff(c, e)):
        return cell, 0
    d, f = half(diff(a, b)), half(diff(c, e))
    u, v = half(plus(a, b)), half(plus(c, e))
    tag = 0
    if d != Z and herm(f) == times(herm(J), herm(d)):
        d, f, tag = times(J, d), times(I, f), 1
    elif f != Z and herm(d) == times(herm(J), herm(f)):
        d, f, tag = times(I, d), times(J, f), 2
    return (plus(u, d), diff(u, d), plus(v, f), diff(v, f)), tag


def freeze(f):
    return tuple(tuple(cell) for cell in f)


def transport(f, p, inverse=False):
    result = [list(cell) for cell in f]
    current = [0] * NX
    for r in range(4):
        if r == 3:
            edges = [(((p + 2 * a) % NX) * NY + y,
                      ((p + 2 * a + 1) % NX) * NY + y)
                     for a in range(NX // 2) for y in range(NY)]
        else:
            edges = [(x * NY + (p + 2 * a) % NY,
                      x * NY + (p + 2 * a + 1) % NY)
                     for x in range(NX) for a in range(NY // 2)]
        for s, t in edges:
            result[s][r], result[t][r] = contact(f[s][r], f[t][r], inverse)
            if r == 3:
                current[s // NY] += charge(result[t][r]) - charge(f[t][r])
    return freeze(result), current


def step(f, p):
    c, current = transport(f, p)
    values = tuple(collide(cell) for cell in c)
    return c, tuple(v[0] for v in values), tuple(v[1] for v in values), current


def reverse(f, p):
    b = tuple(collide(cell)[0] for cell in f)
    return transport(b, 1 - p, True)[0], 1 - p


def accounts(f):
    material = radiation = h = Z
    q = 0
    for a, b, c, e in f:
        material = plus(material, plus(a, b))
        radiation = plus(radiation, plus(c, e))
        for word in (a, b, c, e):
            h, q = plus(h, herm(word)), q + charge(word)
    return material, radiation, h, q


def residue(a):
    # rho = j^2 = 1 modulo lambda = 1-j; O/(lambda) = F5.
    return sum(a) % 5


def gap_zero_types(f):
    return tuple((residue(diff(cell[0], cell[1])) == 0,
                  residue(diff(cell[2], cell[3])) == 0) for cell in f)


def mirror(f):
    return tuple(f[((-x) % NX) * NY + (-y) % NY]
                 for x in range(NX) for y in range(NY))


def odd_corr_sign(f):
    return tuple(tuple(minus(w) if x % 2 and r == 3 else w
                       for r, w in enumerate(f[x * NY + y]))
                 for x in range(NX) for y in range(NY))


def seed(d, k):
    result = []
    for x in range(NX):
        for y in range(NY):
            clk = minus(twice(O)) if x == 0 else twice(O) if x == 2 else Z
            corr = twice(power(R, k)) if (x, y) == (0, 0) else (
                minus(twice(power(R, k))) if (x, y) == (2, 0) else Z)
            result.append((d, minus(d), clk, corr))
    return tuple(result)


def run():
    global NX, NY
    assert times(J, I) == O and power(R, 5) == O
    materials = {"1": O, "J2": times(J, J), "Jinv2": times(I, I)}
    records = []
    phase_series_checks = 0
    covariance_checks = 0
    for label, d in materials.items():
        for k in range(5):
            f = g = seed(d, k)
            initial = f
            assert mirror(initial) == initial
            initial_account = accounts(f)
            currents = [[0] * NX, [0] * NX]
            period = 14 if label == "1" else 12
            for tick in range(period):
                p = tick % 2
                left, right = step(f, p), step(g, 1 - p)
                assert left[2] == right[2], (label, k, tick, "B tags")
                for a, b in ((f, g), (left[0], right[0]), (left[1], right[1])):
                    assert b == mirror(a) == odd_corr_sign(a)
                    assert all(herm(u) == herm(v) and charge(u) == charge(v)
                               for cell_a, cell_b in zip(a, b)
                               for u, v in zip(cell_a, cell_b))
                    assert all(a[x * NY + y] == b[x * NY + y]
                               for x in (0, 2) for y in range(NY))
                    assert accounts(a) == accounts(b) == initial_account
                    phase_series_checks += 1
                assert reverse(left[1], 1 - p) == (f, p)
                assert reverse(right[1], p) == (g, 1 - p)
                for index, result in enumerate((left, right)):
                    currents[index] = [a + b for a, b in zip(currents[index], result[3])]
                f, g = left[1], right[1]
                if tick + 1 < period:
                    assert (f, (tick + 1) % 2) != (initial, 0)
            assert f == g == initial
            assert currents[0] == [-x for x in currents[1]]
            assert len(set(currents[0])) == 1 and currents[0][0] != 0
            records.append({"material": label, "k": k, "period": period,
                            "cut_current_p0": currents[0][0],
                            "cut_current_p1": currents[1][0],
                            "same_all_slot_h_q_history": True,
                            "same_peak_words_history": True,
                            "same_B_tags_history": True})
    # Additional deterministic fields audit the unrestricted reflection identity.
    palette = [Z, O, minus(O), R, minus(R), J, I, twice(O), twice(R)]
    for n in range(64):
        f = tuple(tuple(palette[(n + i * (r + 1) + r * r) % len(palette)]
                        for r in range(4)) for i in range(NX * NY))
        for p in (0, 1):
            a, b = step(f, p), step(mirror(f), 1 - p)
            assert mirror(a[0]) == b[0] and mirror(a[1]) == b[1]
            covariance_checks += 1
    # The zero/nonzero residue type of each onsite gap is a global invariant.
    # Test arbitrary added rows; retain the exact 4x2 source at y=0,1.
    extension_runs = 0
    blocked_odd_B_sites_checked = 0
    residue_step_checks = 0
    for extended_ny in (4, 6):
        for label, d in materials.items():
            for k in range(5):
                for initial_p in (0, 1):
                    NX, NY = 4, 2
                    original = seed(d, k)
                    NX, NY = 4, extended_ny
                    f = tuple(original[x * 2 + y] if y < 2 else
                              tuple(palette[(x * 3 + y * (r + 1) + k + r) % len(palette)]
                                    for r in range(4))
                              for x in range(NX) for y in range(NY))
                    types = gap_zero_types(f)
                    initial_account = accounts(f)
                    blocked = tuple(x * NY + y for x in (1, 3) for y in (0, 1))
                    assert all(types[index] == (False, True) for index in blocked)
                    p = initial_p
                    for _ in range(32):
                        c, b, tags, _ = step(f, p)
                        assert all(residue(a) == residue(z)
                                   for old, new in zip(f, c) for a, z in zip(old, new))
                        assert gap_zero_types(c) == gap_zero_types(b) == types
                        assert all(tags[index] == 0 for index in blocked)
                        assert accounts(c) == accounts(b) == initial_account
                        assert reverse(b, 1 - p) == (f, p)
                        f, p = b, 1 - p
                        residue_step_checks += 1
                        blocked_odd_B_sites_checked += len(blocked)
                    extension_runs += 1
    NX, NY = 4, 2
    result = {"status": "PASS", "source_pin": "1317209e2fa3a8165513d9910f866e9348dc09e6",
              "scope": "finite audit of proved reflection and passive-reading obstructions",
              "integer_basis": ["1", "rho", "rho^2", "rho^3"],
              "paired_trajectories": len(records),
              "phase_series_checks": phase_series_checks,
              "general_field_covariance_checks": covariance_checks,
              "extension_runs": extension_runs,
              "gap_residue_invariant_step_checks": residue_step_checks,
              "blocked_odd_source_B_site_checks": blocked_odd_B_sites_checked,
              "records": records}
    payload = json.dumps(records, sort_keys=True, separators=(",", ":")).encode("ascii")
    result["records_sha256"] = hashlib.sha256(payload).hexdigest()
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    run()
