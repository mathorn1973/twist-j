#!/usr/bin/env python3
"""Independent exact audit of the proposed scheduled contact detector.

NON-CANONICAL. Uses only verify_phase.py's independently written trace-lattice
arithmetic and H3 law. No native_detector code is imported or inspected.
The externally supplied contact schedule is not an autonomous H3 embedding.
"""

import hashlib
import json
from functools import lru_cache

import verify_phase as r

R, X, Y, P = 22, 3, 11, 32
S, A, Z = (33, 34), (35, 36), (37, 38)
JP = r.minus(r.root(3), r.root(2))  # j-j^4, with j=rho^3


@lru_cache(maxsize=None)
def h(a):
    return r.norm(a)


@lru_cache(maxsize=None)
def q(a):
    return r.stock(a)


@lru_cache(maxsize=None)
def audited_pair(a, b, backwards=False):
    gap = r.minus(a, b)
    if not r.even(gap):
        return a, b
    u = r.divide(r.plus(a, b), 2)
    v = r.divide(gap, 2)
    v = tuple(v[(i+(1 if backwards else -1)) % 5] for i in range(5))
    aa, bb = r.plus(u, v), r.minus(u, v)
    assert r.plus(a, b) == r.plus(aa, bb)
    assert r.plus(h(a), h(b)) == r.plus(h(aa), h(bb))
    assert q(a)+q(b) == q(aa)+q(bb)
    return aa, bb


@lru_cache(maxsize=None)
def native(field, p):
    result = r.tick(field, p)
    return result[0], result[1]


@lru_cache(maxsize=None)
def inverse_native(field, p):
    middle, _ = r.b_stage(field)
    original, _ = r.c_stage(middle, 1-p, True)
    assert native(original, 1-p) == (field, p)
    return original, 1-p


def phase_pair(m):
    u = r.times(2, r.root(3*m))
    return u, r.times(-1, u)


PHASE = {phase_pair(m): m for m in range(5)}


def account(words):
    lm = lr = hh = r.ZERO
    total = 0
    for i, value in enumerate(words):
        if i < 32 and i % 4 < 2:
            lm = r.plus(lm, value)
        else:
            lr = r.plus(lr, value)
        hh = r.plus(hh, h(value))
        total += q(value)
    return lm, lr, hh, total


class Detector:
    def __init__(self, d, k, bit, archive):
        self.words = [w for cell in r.seed(d, k) for w in cell]
        self.words += [JP, *phase_pair(0), *phase_pair(0), *phase_pair(archive)]
        self.p = bit
        self.operations = []
        self.source_q = sum(q(w) for w in self.words[:32])
        self.q_min = self.q_max = self.source_q
        self.source_changes = 0
        self.tick_count = 0
        self.sample_count = 0

    def source(self):
        return tuple(tuple(self.words[4*i:4*i+4]) for i in range(8))

    def phase(self, pair):
        return PHASE[tuple(self.words[i] for i in pair)]

    def c(self, a, b, count=1):
        assert a != b
        # All proposed C contacts connect radiation words.
        assert all(i >= 32 or i % 4 >= 2 for i in (a, b))
        for _ in range(count):
            left, right = self.words[a], self.words[b]
            aa, bb = audited_pair(left, right)
            for idx, old, new in ((a, left, aa), (b, right, bb)):
                if idx < 32:
                    self.source_q += q(new)-q(old)
                    self.source_changes += int(old != new)
            self.q_min = min(self.q_min, self.source_q)
            self.q_max = max(self.q_max, self.source_q)
            self.words[a], self.words[b] = aa, bb
            self.operations.append(("C", a, b))

    def f(self):
        after, p = native(self.source(), self.p)
        self.words[:32] = [w for cell in after for w in cell]
        self.p = p
        assert self.source_q == sum(q(w) for w in self.words[:32])
        self.tick_count += 1
        self.operations.append(("F",))

    def H(self, control, target, delta):
        assert self.words[control] == r.ZERO or not r.even(self.words[control])
        before = tuple(self.words)
        m = self.phase(target)
        advance = delta if self.words[control] == r.ZERO else 0
        rr = 2*delta % 5
        self.c(control, target[0])
        self.c(*target, rr)
        self.c(control, target[0], 4)
        self.c(*target, 5-rr)
        expect = list(before)
        expect[target[0]], expect[target[1]] = phase_pair(m+advance)
        assert tuple(self.words) == tuple(expect), ("H", delta, control, target)

    def K(self, source, target, selected, delta):
        before = tuple(self.words)
        assert self.words[R] == r.times(2, r.ONE) and self.words[P] == JP
        source_phase, target_phase = self.phase(source), self.phase(target)
        ss = 3*(1-selected) % 5
        n = len(self.operations)
        self.c(*source, ss)
        self.c(R, source[0], 2)
        self.c(R, P)
        self.H(P, target, delta)
        self.c(R, P, 4)
        self.c(R, source[0], 3)
        self.c(*source, 5-ss)
        expect = list(before)
        expect[target[0]], expect[target[1]] = phase_pair(target_phase+(delta if source_phase == selected else 0))
        assert tuple(self.words) == tuple(expect), ("K", selected, delta, source_phase)
        assert len(self.operations)-n == 25

    def form_scratch(self):
        assert self.phase(S) == 0
        self.H(Y, S, 1)
        self.c(X, Y)
        self.H(Y, S, 2)
        self.c(X, Y, 4)

    def clear_scratch(self):
        self.c(X, Y)
        self.H(Y, S, -2)
        self.c(X, Y, 4)
        self.H(Y, S, -1)
        assert self.phase(S) == 0

    def sample(self, orientation):
        before_source = self.source()
        before_bit = self.p
        before = tuple(self.words)
        before_account = account(before)
        n = len(self.operations)
        self.form_scratch()
        cls = self.phase(S)
        assert cls in (0, 1, 2, 3)
        self.K(S, A, 0, orientation)
        self.K(S, A, 2, -orientation)
        self.clear_scratch()
        assert self.source() == before_source and self.p == before_bit
        assert all(self.words[i] == before[i] for i in range(39) if i not in A)
        assert account(self.words) == before_account
        assert len(self.operations)-n == 100
        self.sample_count += 1
        return cls

    def reverse_all(self):
        for op in reversed(self.operations):
            if op[0] == "F":
                previous, bit = inverse_native(self.source(), self.p)
                self.words[:32] = [w for cell in previous for w in cell]
                self.p = bit
            else:
                _, a, b = op
                self.words[a], self.words[b] = audited_pair(self.words[a], self.words[b], True)


def check_primitives():
    cases = 0
    for selected in range(5):
        for source_phase in range(5):
            for target_phase in range(5):
                for delta in (1, 2, 3, 4):
                    det = Detector("1", 0, 0, 0)
                    det.words[S[0]], det.words[S[1]] = phase_pair(source_phase)
                    det.words[A[0]], det.words[A[1]] = phase_pair(target_phase)
                    initial = tuple(det.words)
                    det.K(S, A, selected, delta)
                    assert det.phase(A) == (target_phase+(delta if source_phase == selected else 0)) % 5
                    det.reverse_all()
                    assert tuple(det.words) == initial
                    cases += 1
    assert cases == 500
    return cases


def check_case(label, k, bit, archive):
    det = Detector(label, k, bit, archive)
    initial, initial_bit = tuple(det.words), det.p
    initial_account = account(initial)
    assert initial_account[0] == r.ZERO and initial_account[1] == JP
    assert initial_account[3] == (133 if label == "1" else 213)
    native_case = r.audit_case(label, k, bit)
    negative = int(native_case["W"] < 0)
    classes = [0]*4
    for _ in range(84):
        det.f()
        classes[det.sample(1)] += 1
    assert det.source() == r.seed(label, k) and det.p == bit
    a84 = det.phase(A)
    assert a84 == ((84//native_case["T"])*(native_case["W"]//5)) % 5
    assert a84 in ((3, 4) if negative else (1, 2))
    before_a = a84
    det.K(A, Z, 3, 1)
    det.K(A, Z, 4, 1)
    assert det.phase(A) == before_a
    assert det.phase(Z) == (archive+negative) % 5
    for _ in range(84):
        det.f()
        det.sample(-1)
    final = tuple(det.words)
    expected = list(initial)
    expected[Z[0]], expected[Z[1]] = phase_pair(archive+negative)
    assert final == tuple(expected) and det.p == initial_bit
    assert account(final) == initial_account
    assert det.phase(A) == det.phase(S) == 0
    assert det.tick_count == det.sample_count == 168
    pulses = sum(op[0] == "C" for op in det.operations)
    assert pulses == 16850
    result = {"d": label, "k": k, "p": bit, "archive_in": archive,
              "archive_out": det.phase(Z), "W": native_case["W"],
              "A_at_84": a84, "classes_first84": classes,
              "source_Q_range": [det.q_min, det.q_max],
              "source_word_changes_during_C": det.source_changes,
              "source_F": det.tick_count, "added_C_attempts": pulses,
              "Q_total": initial_account[3],
              "final_state_sha256": hashlib.sha256(json.dumps([final, det.p], separators=(",", ":")).encode()).hexdigest()}
    det.reverse_all()
    assert tuple(det.words) == initial and det.p == initial_bit
    return result


def main():
    assert r.stock(JP) == 5 and r.norm(JP) == r.plus(r.times(2, r.ONE), r.times(-1, r.plus(r.root(1), r.root(4))))
    primitive_cases = check_primitives()
    results = [check_case(label, k, p, m)
               for label in r.MATERIALS for k in range(5) for p in (0, 1) for m in range(5)]
    # reverse_all audits the literal reversed schedule using inverse C.
    # The identity C^-1=C^4 follows algebraically from the order-five gap
    # rotation; reverse_all does not expand each inverse into four pulses.
    output = {"status": "PASS", "scope": "scheduled accepted contacts; not autonomous H3",
              "independent_K_cases": primitive_cases, "detector_cases": len(results),
              "words": 39, "extra_stock": 53,
              "F_per_case": 168, "C_attempts_per_case": 16850,
              "actual_pair_cache": audited_pair.cache_info().currsize,
              "native_source_states": native.cache_info().currsize,
              "cases": results}
    print(json.dumps(output, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
