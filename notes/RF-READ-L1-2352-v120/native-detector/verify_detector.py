#!/usr/bin/env python3
"""NON-CANONICAL contact-level reader of the pinned PR2352 preparations.

Only integer arithmetic, Python standard library. The fixed schedule is
supplied; this is NOT an autonomous H3 enlargement or RF-READ-L1 closure.
All 32 H3 words, its matching bit, and five added words are retained.
Written independently from the stated contact/H3 laws, 2026-12-10.
"""

from collections import Counter
import hashlib
import json

Z = (0, 0, 0, 0)
O = (1, 0, 0, 0)
j = (0, 1, 0, 0)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def neg(x):
    return tuple(-a for a in x)


def sub(x, y):
    return add(x, neg(y))


def sc(n, x):
    return tuple(n * a for a in x)


def mul(x, y):
    result = [0] * 4
    for r in range(4):
        for s in range(4):
            exponent = (r + s) % 5
            coefficient = x[r] * y[s]
            if exponent == 4:
                for t in range(4):
                    result[t] -= coefficient
            else:
                result[exponent] += coefficient
    return tuple(result)


def pw(x, n):
    result = O
    for _ in range(n):
        result = mul(result, x)
    return result


def bar(x):
    result = Z
    for r, coefficient in enumerate(x):
        result = add(result, sc(coefficient, pw(j, (-r) % 5)))
    return result


rho = pw(j, 2)
J = add(O, rho)
I = neg(add(j, rho))
delta = sub(O, rho)
theta = mul(J, bar(J))
P_FIXED = sub(j, pw(j, 4))


def h(x):
    return mul(x, bar(x))


def q(x):
    value = h(x)
    tr = 4 * value[0] - sum(value[1:])
    assert tr % 2 == 0
    return tr // 2


def even(x):
    return all(a % 2 == 0 for a in x)


def half(x):
    assert even(x)
    return tuple(a // 2 for a in x)


def contact(x, y, inverse=False):
    if not even(sub(x, y)):
        return x, y, False
    c, d = half(add(x, y)), half(sub(x, y))
    d1 = mul(pw(rho, 4) if inverse else rho, d)
    return add(c, d1), sub(c, d1), True


def collision(cell):
    a, b, u, v = cell
    if not even(sub(a, b)) or not even(sub(u, v)):
        return tuple(cell), 0
    c, d = half(add(a, b)), half(sub(a, b))
    e, f = half(add(u, v)), half(sub(u, v))
    if d != Z and h(f) == mul(theta, h(d)):
        d, f, tag = mul(J, d), mul(I, f), 1
    elif f != Z and h(d) == mul(theta, h(f)):
        d, f, tag = mul(I, d), mul(J, f), 2
    else:
        tag = 0
    return (add(c, d), sub(c, d), add(e, f), sub(e, f)), tag


def ix(x, y, rail):
    return 4 * (2 * x + y) + rail


X, Y, DM = ix(0, 0, 3), ix(1, 0, 3), ix(2, 0, 3)
# This reference is already present in the funded H3 preparation.
R = ix(2, 1, 2)
P, T, TM, A, AM = 32, 33, 34, 35, 36
MATERIAL = {'ONE': O, 'J2': mul(J, J), 'INVJ2': mul(I, I)}
PERIOD = {'ONE': 14, 'J2': 12, 'INVJ2': 12}
# Prepared current is negative at p=0 precisely at these k.
NEGATIVE_K = {'ONE': (1, 3), 'J2': (0, 4), 'INVJ2': (2,)}
CURRENT_P0 = {'ONE': (5, -5, 5, -5, 5),
              'J2': (-5, 5, 5, 5, -5),
              'INVJ2': (15, 15, -15, 15, 15)}


def seed(family, k, archive=0):
    words = [Z] * 32
    d = MATERIAL[family]
    for x in range(4):
        for y in range(2):
            words[ix(x, y, 0)] = d
            words[ix(x, y, 1)] = neg(d)
            words[ix(x, y, 2)] = sc(-2 if x == 0 else 2 if x == 2 else 0, O)
    words[X] = sc(2, pw(rho, k))
    words[DM] = neg(words[X])
    value = sc(2, pw(j, archive))
    return words + [P_FIXED, sc(2, O), sc(-2, O), value, neg(value)]


def sum_words(words):
    value = Z
    for word in words:
        value = add(value, word)
    return value


def accounts(words):
    matter = [words[i] for i in range(32) if i % 4 < 2]
    radiation = [words[i] for i in range(32) if i % 4 >= 2] + words[32:]
    hh = sum_words([h(word) for word in words])
    return sum_words(matter), sum_words(radiation), hh, sum(q(word) for word in words)


def cword(a, b, n=1):
    return [('C', a, b)] * n


def conditional_zero(controller, a, am, r):
    # Chronological T, B^r, T^4, B^(5-r).
    return (cword(controller, a) + cword(a, am, r)
            + cword(controller, a, 4) + cword(a, am, 5-r))


def K(b, shift, d, dm, a, am):
    """Fixed phase equality gate. No run-time k, p, q, or branch oracle."""
    assert 0 <= b < 5 and 1 <= shift < 5
    s = (3 * (1-b)) % 5
    r = (2 * shift) % 5
    W = cword(R, d, 2) + cword(R, P)
    Wi = cword(R, P, 4) + cword(R, d, 3)
    return (cword(d, dm, s) + W + conditional_zero(P, a, am, r)
            + Wi + cword(d, dm, (-s) % 5))


def schedule(family):
    selected = sorted((2*k) % 5 for k in NEGATIVE_K[family])
    before = [op for b in selected for op in K(b, 1, X, DM, T, TM)]
    # On the prepared carrier K(b,4) undoes K(b,1); all constituents
    # are globally bijective whether or not the promise holds.
    after = [op for b in reversed(selected) for op in K(b, 4, X, DM, T, TM)]
    return (before + [('F',)] + cword(X, Y)
            + conditional_zero(Y, T, TM, 2)
            + K(1, 1, T, TM, A, AM)
            + conditional_zero(Y, T, TM, 3) + cword(X, Y, 4)
            + [('F',)] * (PERIOD[family]-1) + after)


def h3_pairs(p):
    pairs = []
    for rail in range(4):
        if rail == 3:
            for y in range(2):
                for start in range(p, p+4, 2):
                    pairs.append((ix(start % 4, y, rail), ix((start+1) % 4, y, rail)))
        else:
            for x in range(4):
                pairs.append((ix(x, p, rail), ix(x, 1-p, rail)))
    assert len(pairs) == 16
    return pairs


def raw_tick(words, p):
    result = words.copy()
    for a, b in h3_pairs(p):
        result[a], result[b], _ = contact(result[a], result[b])
    for site in range(8):
        result[4*site:4*site+4], _ = collision(result[4*site:4*site+4])
    return result, 1-p


class Audit:
    def __init__(self, words, p):
        self.words, self.p = words.copy(), p
        self.initial_account = accounts(words)
        self.digest = hashlib.sha256()
        self.counts = Counter()
        self.changed_source = 0
        self.peak_source_account_deviation = 0
        self.initial_source_q = sum(q(w) for w in words[:32])

    def record(self, kind, event):
        assert accounts(self.words) == self.initial_account
        self.digest.update((json.dumps([kind, event, self.p, self.words],
                                      separators=(',', ':'))+'\n').encode())
        self.peak_source_account_deviation = max(self.peak_source_account_deviation,
            abs(sum(q(w) for w in self.words[:32])-self.initial_source_q))

    def C(self, a, b, origin):
        old = self.words[a], self.words[b]
        u, v, admitted = contact(*old)
        assert contact(u, v, inverse=True)[:2] == old
        assert (sum(u)-sum(old[0])) % 5 == (sum(v)-sum(old[1])) % 5 == 0
        assert (q(u)-q(old[0])) % 5 == (q(v)-q(old[1])) % 5 == 0
        self.words[a], self.words[b] = u, v
        self.counts[origin+'_contacts'] += 1
        self.counts[origin+('_accepted' if admitted else '_refused')] += 1
        if (u, v) != old and (a < 32 or b < 32) and origin == 'extra':
            self.changed_source += 1
        self.record('C', [a, b, admitted, origin])

    def F(self):
        before, old_p = self.words.copy(), self.p
        for a, b in h3_pairs(self.p):
            self.C(a, b, 'native')
        for site in range(8):
            lo = 4*site
            old = tuple(self.words[lo:lo+4])
            new, tag = collision(old)
            assert collision(new)[0] == old
            self.words[lo:lo+4] = new
            self.counts['B'+str(tag)] += 1
            self.record('B', [site, tag])
        self.p = 1-self.p
        self.counts['F_ticks'] += 1
        self.record('bit', self.p)
        # Direct inverse of the actual native tick, not an inverse fixture.
        back = self.words.copy()
        for site in range(8):
            lo = 4*site
            back[lo:lo+4], _ = collision(back[lo:lo+4])
        for a, b in h3_pairs(old_p):
            back[a], back[b], _ = contact(back[a], back[b], inverse=True)
        assert back == before

    def run(self, program):
        for instruction in program:
            if instruction[0] == 'C':
                self.C(*instruction[1:], origin='extra')
            else:
                assert instruction == ('F',)
                self.F()


def norm_blindness():
    # Exact finite audit accompanying the all-block proof in the note.
    records = []
    for family in MATERIAL:
        for k in range(5):
            a, b = seed(family, k), seed(family, k)
            p, r = 0, 1
            for tick in range(PERIOD[family]+1):
                assert [h(v) for v in a[:32]] == [h(v) for v in b[:32]]
                assert [q(v) for v in a[:32]] == [q(v) for v in b[:32]]
                for slot in range(32):
                    x = (slot // 4) // 2
                    if not (slot % 4 == 3 and x % 2 == 1):
                        assert a[slot] == b[slot]
                a, p = raw_tick(a, p)
                b, r = raw_tick(b, r)
            records.append([family, k, PERIOD[family]+1])
    return records


def main():
    assert mul(J, I) == O and q(P_FIXED) == 5
    rows = []
    trajectory_digest = hashlib.sha256()
    negative_count = 0
    for family in MATERIAL:
        program = schedule(family)
        for k in range(5):
            for p in (0, 1):
                flag = (k in NEGATIVE_K[family]) ^ bool(p)
                assert flag == (CURRENT_P0[family][k] * (-1 if p else 1) < 0)
                negative_count += int(flag)
                for m in range(5):
                    initial = seed(family, k, m)
                    audit = Audit(initial, p)
                    audit.run(program)
                    expected = seed(family, k, (m+flag) % 5)
                    assert audit.words == expected and audit.p == p
                    assert audit.words[:35] == initial[:35]
                    assert audit.initial_account[3] == (80 if family == 'ONE' else 160)+37
                    assert audit.changed_source > 0
                    # The occupied archive is translated, never overwritten.
                    # D^5 is identity on the complete prepared carrier.
                    cyc, cp = audit.words, audit.p
                    for _ in range(4):
                        for op in program:
                            if op[0] == 'C':
                                u, v = op[1:]
                                cyc[u], cyc[v], _ = contact(cyc[u], cyc[v])
                            else:
                                cyc, cp = raw_tick(cyc, cp)
                    assert cyc == initial and cp == p
                    # Optional five-contact read pulse has exact recovery.
                    # At blank initial memory, its second cut exposes q(R)=8 or 3.
                    probe = expected.copy()
                    for n in range(1, 6):
                        probe[R], probe[A], _ = contact(probe[R], probe[A])
                        assert accounts(probe) == accounts(expected)
                        if n == 2 and m == 0:
                            assert q(probe[R]) == (3 if flag else 8)
                    assert probe == expected
                    digest = audit.digest.hexdigest()
                    trajectory_digest.update(digest.encode())
                    rows.append({'family': family, 'k': k, 'p': p, 'old_memory': m,
                        'negative_flag': int(flag), 'new_memory': (m+flag) % 5,
                        'Q': audit.initial_account[3], 'counts': dict(audit.counts),
                        'changed_source_extra_contacts': audit.changed_source,
                        'max_abs_source_Q_deviation': audit.peak_source_account_deviation,
                        'primitive_trace_sha256': digest})
    blindness = norm_blindness()
    out = {'status': 'PASS', 'scope': 'supplied fixed contact schedule plus native H3 ticks; NOT autonomous H3',
           'source_commit': '1317209e2fa3a8165513d9910f866e9348dc09e6',
           'words': 37, 'added_words': 5, 'added_Q': 37,
           'cases': len(rows), 'negative_original_cases': negative_count,
           'all_primitive_traces_sha256': trajectory_digest.hexdigest(),
           'norm_blindness_cases': blindness,
           'schedules': {f: {'extra_C': sum(op[0]=='C' for op in schedule(f)),
                             'F_ticks': sum(op[0]=='F' for op in schedule(f)),
                             'schedule_sha256': hashlib.sha256(json.dumps(schedule(f), separators=(',', ':')).encode()).hexdigest()}
                         for f in MATERIAL}, 'cases_detail': rows}
    print(json.dumps(out, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
