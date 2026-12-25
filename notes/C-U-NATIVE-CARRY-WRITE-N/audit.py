#!/usr/bin/env python3
"""NON-CANONICAL C-U-NATIVE-CARRY-WRITE-N. Finite exact audit only.
Author: A. M. Thorn. License: Apache-2.0.
No physical source loading, repeated apparatus, L6 measure or public status.
"""
from itertools import product

CHECKS = 0


def check(condition: bool, label: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(label)


def ga(x):
    p1, p4, p1p, p4p, q, r = x
    return p4, p1, p4p, p1p, q, r


def gb(x):
    p1, p4, p1p, p4p, q, r = x
    return tuple(t % 5 for t in (-p1p, -p4p, -p1, -p4, -q, -r))


def gc(x):
    p1, p4, p1p, p4p, q, r = x
    return tuple(t % 5 for t in
                 (2-p1p, 1-p4p+r, 2-p1, 1-p4-r, 1-q, -r))


def gd(x):
    return tuple((a-b) % 5 for a, b in zip((2, 1, 3, 4, 1, 1), x))


def ge(x):
    return tuple((a-b) % 5 for a, b in zip((2, 1, 3, 4, 2, 1), x))


GENS = ga, gb, gc, gd, ge
NAMES = 'abcde'


def trace(x):
    return sum(x) % 5


def pointer(x):
    return (x[0]+x[2]) % 5


def read(x):
    return pointer(x)**2 % 5


def transition(x, bit):
    return GENS[(trace(x)+2*bit) % 5](x)


def theta(n):
    return n.bit_count() % 2


def native(x, n):
    return transition(x, theta(n))


def seed(a):
    return 0, 0, 0, 0, (a+1) % 5, 0


def word_run(x, word):
    states, names = [x], []
    for bit in word:
        names.append(NAMES[(trace(x)+2*bit) % 5])
        x = transition(x, bit)
        states.append(x)
    return states, ''.join(names)


sheet_count = 0
for x in product(range(5), repeat=6):
    z = trace(x)
    traces = (z, -z % 5, (2-z) % 5, (2-z) % 5, (3-z) % 5)
    for i, gen in enumerate(GENS):
        check(gen(gen(x)) == x, 'native involution transcription')
        check(trace(gen(x)) == traces[i], 'native trace transcription')
    if z in (1, 4):
        sheet_count += 1
        for bit in (0, 1):
            y = transition(x, bit)
            check(trace(y) == (4 if bit == 0 else 1), 'sheet closure')
            check(pointer(y) == -pointer(x) % 5, 'autonomous pointer sign')
            check(read(y) == read(x), 'permanent protected reading')
check(sheet_count == 6250, 'complete synchronized domain')
print('A NATIVE: 15625 states, five exact maps; 6250 synchronized states, both bits PASS')

expected = [(2, 1, 3, 4, 0, 1), (2, 1, 3, 4, 0, 1),
            (0, 0, 0, 0, 4, 2), (0, 0, 0, 0, 4, 2), (0, 0, 1, 3, 1, 1)]
expected_words = ['bbd', 'cce', 'dbd', 'ebd', 'ace']
paths = []
ready = (0, 0, 0, 0, 1, 0)
for a in range(5):
    path, names = word_run(seed(a), (0, 1, 1))
    paths.append(path)
    check(path[-1] == expected[a], 'frozen three-step state')
    check(names == expected_words[a], 'frozen selected native words')
    check(read(path[0]) == 0 and path[0][:4] == (0, 0, 0, 0), 'common pointer ready')
    carry = (a+1)//5
    check(pointer(path[-1]) == read(path[-1]) == carry, 'native carry transfer')
    check(carry == (1-(a+1)**4) % 5, 'degree-four carry function')
    source = (0, 0, 0, 0, a, 0)
    loaded = tuple((u+v) % 5 for u, v in zip(source, ready))
    check(loaded == seed(a), 'affine CSUM loading')
    check(tuple((v-u) % 5 for u, v in zip(source, loaded)) == ready,
          'loading inverse with source retained')
    x = path[-1]
    for n in range(3, 259):
        check(read(x) == carry, 'native-tail finite regression')
        x = native(x, n)
    levels = [path[-1]]
    for depth in range(9):
        for x in levels:
            check(trace(x) in (1, 4) and read(x) == carry, 'all short continuation words')
        levels = [transition(x, bit) for x in levels for bit in (0, 1)]
check(expected[0] == expected[1] and expected[2] == expected[3], 'source mergers')
check(len(set(expected)) == 3, 'three complete endpoint classes')
check([read(x) for x in expected] == [0, 0, 0, 0, 1], 'binary output table')
print('B WRITE: selected words bbd,cce,dbd,ebd,ace; stored carry 0,0,0,0,1 PASS')

survivors = []
phase_failures = []
for word in product((0, 1), repeat=3):
    endpoints = [word_run(seed(a), word)[0][-1] for a in range(5)]
    good = all(trace(x) in (1, 4) and read(x) == (a+1)//5
               for a, x in enumerate(endpoints))
    if good:
        survivors.append(word)
    else:
        phase_failures.append((word, tuple(read(x) for x in endpoints)))
check((0, 1, 1) in survivors and len(phase_failures) > 0, 'phase condition is necessary')
for n0 in range(64):
    word = tuple(theta(n0+k) for k in range(3))
    for a in range(5):
        x = seed(a)
        for n in range(n0, n0+3):
            x = native(x, n)
        check(x == word_run(seed(a), word)[0][-1], 'actual-clock prefix correspondence')
        if word in survivors:
            check(read(x) == (a+1)//5 and trace(x) in (1, 4), 'admitted actual start')
print('C PHASE CLASS: ' + ','.join(''.join(map(str, w)) for w in survivors))

bad_ready = []
for a in range(5):
    perturbed = (0, 1, 0, 0, a, 0)
    check(read(perturbed) == 0 and trace(perturbed) == trace(seed(a)),
          'perturbation preserves zero reading and input sheet')
    final = word_run(perturbed, (0, 1, 1))[0][-1]
    if read(final) != (a+1)//5:
        bad_ready.append((a, read(final)))
check(bool(bad_ready), 'full ready data cannot be dropped')
print('D READY CONTROL: zero pointer alone insufficient; (input,wrong output)=' + str(bad_ready))

completion = paths[4]
for a, path in enumerate(paths):
    check((read(completion[0]), read(path[0])) == (0, 0), 'product initial labels')
    for n in (2, 3):
        check((read(completion[n]), read(path[n])) == (1, (a+1)//5),
              'constant completion and data pair')
check(read(completion[1]) == 0 and read(paths[1][1]) == 1,
      'early data transient is not completion')
check(any(trace(path[2]) not in (1, 4) for path in paths),
      'two-tick correctness is not arbitrary-tail synchronization')
print('E PRODUCT: actual prefix correct at tick 2; arbitrary-tail retention from tick 3')

zero_detector = {}
for q in range(5):
    final = word_run((0, 0, 0, 0, q, 0), (0, 1, 1))[0][-1]
    zero_detector[q] = read(final)
    check(read(final) == int(q == 0), 'native zero detector')
for a in range(5):
    bits = [zero_detector[(a+i) % 5] for i in range(1, 5)]
    for h in range(31):
        whole, rem = divmod(h, 5)
        stored = whole + sum(bits[:rem])
        check(stored == (a+h)//5, 'general fixed-increment carry from fresh detectors')
for a0 in range(5):
    bank = []
    for m in range(129):
        check(sum(read(x) for x in bank) == (a0+m)//5, 'integer sum of native carry records')
        if m < 128:
            a = (a0+m) % 5
            bank.append(word_run(seed(a), (0, 1, 1))[0][-1])
print('F CONDITIONAL BANK: fixed increments 0..30; complete unit-carry counts through 128 PASS')

truth = [(a+1)//5 for a in range(5)]
for u, v in product(range(5), repeat=2):
    check([(u*a+v) % 5 for a in range(5)] != truth, 'no affine source map computes carry')
check(read(expected[4]) == 1 and read(expected[0]) == 0, 'distinct protected outcomes')
print('G RESET BOUNDARY: no W-changing native edge on X14; carry is not affine')
print(f'RESULT {CHECKS} exact assertions PASS; NON-CANONICAL; one local architecture')
