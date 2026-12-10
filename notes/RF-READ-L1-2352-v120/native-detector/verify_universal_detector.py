#!/usr/bin/env python3
"""One fixed contact-level current reader for all thirty PR2352 seeds.

NON-CANONICAL. The 168-tick / 16850-contact schedule is supplied.
It is NOT an autonomous H3 enlargement. See DETECTOR.md for that boundary.
Arithmetic is independently implemented in verify_detector.py; only exact
integers are used. This program never uses the input labels to select an
operation: one identical PROGRAM acts on every input and occupied archive.
"""

from collections import Counter
from functools import lru_cache
import hashlib
import json

import verify_detector as b

# These memoizations change no arithmetic or predicates.
for _name in ('mul', 'pw', 'bar', 'h', 'q', 'contact', 'collision'):
    setattr(b, _name, lru_cache(maxsize=None)(getattr(b, _name)))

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


def main():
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
    print(json.dumps(out, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
