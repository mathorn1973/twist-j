#!/usr/bin/env python3
"""TWIST-J #2352: exact harmonic classifier and reversible contact reader.

NON-CANONICAL / candidate-T, candidate-C / proposed v120 research note.
Source: 1317209e2fa3a8165513d9910f866e9348dc09e6.
Python standard library, integer arithmetic only; no network or other files.

This is a fixed scheduled contact circuit plus 168 native H3 advances.
It is NOT an autonomous enlargement of H3: its contact schedule is supplied.
Run: python3 overeni_2352.py > VYSLEDKY.json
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


def seed_configured(family, k, archive=0):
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


# Preserve the arithmetic and prepared source under a separate namespace.
# No input name or expected output controls the actual contact program.
from types import SimpleNamespace
b = SimpleNamespace(**{k: v for k, v in globals().copy().items()
                       if not k.startswith("_")})
b.seed = seed_configured

from collections import Counter
from functools import lru_cache
import hashlib
import json


# These memoizations change no arithmetic or predicates.
for _name in ('mul', 'pw', 'bar', 'h', 'q', 'contact', 'collision'):
    setattr(b, _name, lru_cache(maxsize=None)(getattr(b, _name)))
    globals()[_name] = getattr(b, _name)

S, SM, ACC, ACCM, OUT, OUTM = 33, 34, 35, 36, 37, 38


def G(inverse=False):
    if not inverse:
        return (b.conditional_zero(b.Y, S, SM, 2) + b.cword(b.X, b.Y)
                + b.conditional_zero(b.Y, S, SM, 4) + b.cword(b.X, b.Y, 4))
    return (b.cword(b.X, b.Y) + b.conditional_zero(b.Y, S, SM, 1)
            + b.cword(b.X, b.Y, 4) + b.conditional_zero(b.Y, S, SM, 3))


def scanner(reverse=False):
    writes = (b.K(0, 4, S, SM, ACC, ACCM) + b.K(2, 1, S, SM, ACC, ACCM)
              if reverse else
              b.K(0, 1, S, SM, ACC, ACCM) + b.K(2, 4, S, SM, ACC, ACCM))
    return G() + writes + G(True)


SCAN = scanner()
UNSCAN = scanner(True)
SIGN_WRITE = b.K(3, 1, ACC, ACCM, OUT, OUTM) + b.K(4, 1, ACC, ACCM, OUT, OUTM)
PROGRAM = ([('F',)] + SCAN) * 84 + SIGN_WRITE + ([('F',)] + UNSCAN) * 84
assert len(SCAN) == len(UNSCAN) == 100 and len(SIGN_WRITE) == 50
assert sum(op[0] == 'C' for op in PROGRAM) == 16850
assert sum(op[0] == 'F' for op in PROGRAM) == 168


def seed(family, k, m):
    memory = b.sc(2, b.pw(b.j, m))
    return b.seed(family, k, 0) + [memory, b.neg(memory)]


@lru_cache(maxsize=None)
def certified_contact(u, v):
    a, c, admitted = b.contact(u, v)
    assert b.contact(a, c, inverse=True)[:2] == (u, v)
    assert b.add(a, c) == b.add(u, v)
    assert b.add(b.h(a), b.h(c)) == b.add(b.h(u), b.h(v))
    assert b.q(a) + b.q(c) == b.q(u) + b.q(v)
    assert (sum(a) - sum(u)) % 5 == (sum(c) - sum(v)) % 5 == 0
    assert (b.q(a) - b.q(u)) % 5 == (b.q(c) - b.q(v)) % 5 == 0
    return a, c, admitted


@lru_cache(maxsize=None)
def certified_collision(cell):
    new, tag = b.collision(cell)
    assert b.collision(new)[0] == cell
    assert b.add(*cell[:2]) == b.add(*new[:2])
    assert b.add(*cell[2:]) == b.add(*new[2:])
    assert b.sum_words([b.h(x) for x in cell]) == b.sum_words([b.h(x) for x in new])
    assert sum(map(b.q, cell)) == sum(map(b.q, new))
    return new, tag


class Audit:
    def __init__(self, words, p):
        self.words, self.p = words.copy(), p
        self.initial_account = b.accounts(words)
        self.initial_source_q = sum(map(b.q, words[:32]))
        self.source_q = self.initial_source_q
        self.max_deviation = 0
        self.counts = Counter()
        self.digest = hashlib.sha256()
        self.flux = [0] * 4
        self.extra_edges = Counter()
        self.marker_counts = Counter()

    def C(self, u, v, origin='extra'):
        old_u, old_v = self.words[u], self.words[v]
        a, c, admitted = certified_contact(old_u, old_v)
        # All extra contacts act inside radiation, with the old CLK reference
        # counted as radiation; no material/radiation linear sum is exchanged.
        if origin == 'extra':
            assert (u >= 32 or u % 4 >= 2) and (v >= 32 or v % 4 >= 2)
        dq = b.q(c) - b.q(old_v)
        if u < 32:
            self.source_q -= dq
        if v < 32:
            self.source_q += dq
        self.max_deviation = max(self.max_deviation, abs(self.source_q-self.initial_source_q))
        self.words[u], self.words[v] = a, c
        self.counts[origin+'_contacts'] += 1
        self.counts[origin+('_accepted' if admitted else '_refused')] += 1
        if origin == 'extra':
            self.extra_edges[(u, v)] += dq
        elif u % 4 == 3:
            self.flux[(u // 4) // 2] += dq
        self.digest.update((json.dumps([u, v, a, c, admitted, origin],
                                      separators=(',', ':'))+'\n').encode())

    def F(self):
        for u, v in b.h3_pairs(self.p):
            self.C(u, v, 'native')
        for cell_id in range(8):
            lo = 4*cell_id
            old = tuple(self.words[lo:lo+4])
            new, tag = certified_collision(old)
            self.words[lo:lo+4] = new
            self.counts['B'+str(tag)] += 1
            self.digest.update((json.dumps(['B', cell_id, new, tag], separators=(',', ':'))+'\n').encode())
        self.p = 1-self.p
        self.counts['F_ticks'] += 1
        self.digest.update(bytes([self.p]))
        assert b.accounts(self.words) == self.initial_account
        assert sum(map(b.q, self.words[:32])) == self.source_q

    def run(self, program):
        for op in program:
            if op[0] == 'C':
                self.C(*op[1:])
            else:
                assert op == ('F',)
                self.F()

    def scan(self, reverse=False):
        original_source, old_p = self.words[:32], self.p
        original_acc = self.words[ACC], self.words[ACCM]
        assert self.words[S:S+2] == [b.sc(2, b.O), b.sc(-2, b.O)]
        assert self.words[b.P] == b.P_FIXED and self.words[b.R] == b.sc(2, b.O)
        self.run(G())
        phase = next(s for s in range(5) if self.words[S] == b.sc(2, b.pw(b.j, s)))
        assert phase in (0, 1, 2, 3)
        self.marker_counts[phase] += 1
        self.run(scanner(reverse)[25:75])
        self.run(G(True))
        delta = (1 if phase == 0 else -1 if phase == 2 else 0) * (-1 if reverse else 1)
        expected = tuple(b.mul(b.pw(b.j, delta % 5), x) for x in original_acc)
        assert (self.words[ACC], self.words[ACCM]) == expected
        assert self.words[:32] == original_source and self.p == old_p
        assert self.words[S:S+2] == [b.sc(2, b.O), b.sc(-2, b.O)]
        assert self.words[b.P] == b.P_FIXED
        assert b.accounts(self.words) == self.initial_account
        return delta


def native_inverse(words, p):
    result = words.copy()
    for cell_id in range(8):
        lo = 4*cell_id
        result[lo:lo+4], _ = b.collision(tuple(result[lo:lo+4]))
    old_p = 1-p
    for u, v in b.h3_pairs(old_p):
        result[u], result[v], _ = b.contact(result[u], result[v], inverse=True)
    return result, old_p


def inverse_program(words, p):
    result = words.copy()
    for op in reversed(PROGRAM):
        if op[0] == 'C':
            u, v = op[1:]
            result[u], result[v], _ = b.contact(result[u], result[v], inverse=True)
        else:
            result, p = native_inverse(result, p)
    return result, p


def reader_audit():
    rows = []
    digest = hashlib.sha256()
    for family in b.MATERIAL:
        for k in range(5):
            for p in (0, 1):
                for m in range(5):
                    initial = seed(family, k, m)
                    audit = Audit(initial, p)
                    signed_blocks = 0
                    for _ in range(84):
                        audit.F()
                        signed_blocks += audit.scan()
                    assert audit.words[:35] == initial[:35] and audit.p == p
                    assert audit.words[ACC] == b.sc(2, b.pw(b.j, signed_blocks % 5))
                    assert audit.flux == [5*signed_blocks]*4
                    winding = b.CURRENT_P0[family][k] * (-1 if p else 1)
                    assert 5*signed_blocks == (84 // b.PERIOD[family]) * winding
                    flag = int(signed_blocks < 0)
                    assert (signed_blocks % 5 in (3, 4)) == bool(flag)
                    audit.run(SIGN_WRITE)
                    assert audit.words[OUT] == b.sc(2, b.pw(b.j, (m+flag) % 5))
                    for _ in range(84):
                        audit.F()
                        audit.scan(True)
                    expected = seed(family, k, (m+flag) % 5)
                    assert audit.words == expected and audit.p == p
                    assert audit.initial_account[3] == (80 if family == 'ONE' else 160)+53
                    assert audit.max_deviation > 0
                    # Check the literal reverse of the complete schedule on all
                    # thirty source states, including all restored auxiliaries.
                    if m == 0:
                        assert inverse_program(audit.words, audit.p) == (initial, p)
                    # Optional visible blank-record pulse: second cut is 8/3.
                    pulse = expected.copy()
                    for step in range(1, 6):
                        pulse[b.R], pulse[OUT], _ = b.contact(pulse[b.R], pulse[OUT])
                        assert b.accounts(pulse) == audit.initial_account
                        if step == 2 and m == 0:
                            assert b.q(pulse[b.R]) == (3 if flag else 8)
                    assert pulse == expected
                    local_digest = audit.digest.hexdigest()
                    digest.update(local_digest.encode())
                    rows.append({'family': family, 'k': k, 'p': p, 'old_memory': m,
                        'signed_blocks_84': signed_blocks, 'native_Q_current_84_each_cut': 5*signed_blocks,
                        'negative_flag': flag, 'new_memory': (m+flag) % 5,
                        'Q': audit.initial_account[3], 'counts': dict(audit.counts),
                        'marker_counts_168': dict(audit.marker_counts),
                        'max_abs_source_Q_deviation': audit.max_deviation,
                        'extra_edge_total_q': [[u, v, amount] for (u, v), amount in sorted(audit.extra_edges.items())],
                        'primitive_trace_sha256': local_digest})
    out = {'status': 'PASS', 'source_commit': '1317209e2fa3a8165513d9910f866e9348dc09e6',
           'scope': 'one supplied fixed contact schedule plus native H3 ticks; NOT autonomous H3',
           'words': 39, 'added_words': 7, 'added_Q': 53, 'cases': len(rows),
           'same_program_all_150_cases': True,
           'extra_contacts': 16850, 'native_H3_ticks': 168,
           'schedule_sha256': hashlib.sha256(json.dumps(PROGRAM, separators=(',', ':')).encode()).hexdigest(),
           'all_primitive_traces_sha256': digest.hexdigest(),
           'certified_distinct_contact_pairs': certified_contact.cache_info().currsize,
           'certified_distinct_H3_cells': certified_collision.cache_info().currsize,
           'rows': rows}
    return out



def trace4(value):
    return 4*value[0] - sum(value[1:])


def harmonic_audit():
    """Recompute the original 30 complete trajectories and common formula."""
    phi = b.neg(b.add(b.rho, b.pw(b.rho, 4)))
    assert b.mul(b.J, phi) == b.pw(b.rho, 3)
    simple = {'ONE': b.add(b.pw(b.rho, 2), b.pw(b.rho, 4)),
              'J2': b.J, 'INVJ2': b.pw(b.rho, 3)}
    rows = []
    for family, material in b.MATERIAL.items():
        coefficient = b.sub(b.mul(b.J, b.sub(b.h(material), b.sc(2, b.O))),
                            b.pw(b.rho, 3))
        for k in range(5):
            for bit in (0, 1):
                initial = b.seed(family, k, 0)[:32]
                words, p = initial.copy(), bit
                account0 = b.accounts(words)
                currents = [0]*4
                for tick in range(1, 15):
                    before, previous_bit = words.copy(), p
                    for left, right in b.h3_pairs(p):
                        old_left, old_right = words[left], words[right]
                        new_left, new_right, _ = certified_contact(old_left, old_right)
                        dq = b.q(new_right) - b.q(old_right)
                        if left % 4 == 3:
                            currents[(left//4)//2] += dq
                            if (left//4) % 2:
                                assert dq == 0
                        else:
                            assert dq == 0
                        words[left], words[right] = new_left, new_right
                    for site in range(8):
                        low = 4*site
                        words[low:low+4], _ = certified_collision(tuple(words[low:low+4]))
                    p = 1-p
                    assert b.accounts(words) == account0
                    assert native_inverse(words, p) == (before, previous_bit)
                    if words == initial and p == bit:
                        break
                else:
                    raise AssertionError('No complete return through 14')
                assert tick == b.PERIOD[family]
                assert len(set(currents)) == 1
                winding = currents[0]
                root = b.pw(b.rho, k)
                small = trace4(b.mul(simple[family], root))
                common = trace4(b.mul(coefficient, root))
                assert small and common and winding
                predicted = (9-6*small) if family == 'INVJ2' else (1-2*small)
                predicted *= 1-2*bit
                assert winding == predicted
                assert (winding > 0) == ((2*bit-1)*common > 0)
                rows.append({'family': family, 'k': k, 'p': bit,
                             'period': tick, 'source_Q': account0[3],
                             'winding': winding, 'small_trace': small,
                             'common_trace': common})
    assert len(rows) == 30
    return rows


def main():
    table = harmonic_audit()
    result = reader_audit()
    result['harmonic_cases'] = table
    result['harmonic_native_ticks'] = sum(row['period'] for row in table)
    result['standalone_integer_verifier'] = True
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
