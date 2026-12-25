#!/usr/bin/env python3
"""Exact L1 audit for issue #994. A. M. Thorn. Apache-2.0.
NON-CANONICAL. No predecessor import or physical interaction claim.
Run in the directory where the exact DETAILS.json should be written.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import json

COUNT = 0
ZERO = (0, 0)
CENTER = (1, 3, 4, 2)
DIGITS = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def check(condition, label):
    global COUNT
    COUNT += 1
    if not condition:
        raise AssertionError('%s at exact assertion %d' % (label, COUNT))


def mod(xs):
    return tuple(x % 5 for x in xs)


def gen(i, x):
    a, b, c, d, q, r = x
    if i == 0:
        return b, a, d, c, q, r
    if i == 1:
        return mod((-c, -d, -a, -b, -q, -r))
    if i == 2:
        return mod((2-c, 1-d+r, 2-a, 1-b-r, 1-q, -r))
    if i == 3:
        return mod((2-a, 1-b, 3-c, 4-d, 1-q, 1-r))
    return mod((2-a, 1-b, 3-c, 4-d, 2-q, 1-r))


def z(x):
    return sum(x) % 5


def step(t, x):
    return gen((z(x) + 2*t) % 5, x)


def chart(x):
    return z(x), mod((x[0]-1, x[1]-3)), mod((x[2]-4, x[3]-2)), x[5]


def unchart(phase, u, v, r):
    return mod((1+u[0], 3+u[1], 4+v[0], 2+v[1],
                phase-sum(u)-sum(v)-r, r))


def exchange(phase, t):
    return int(phase == 1) ^ t


def expected(t, x):
    phase, u, v, r = chart(x)
    e = exchange(phase, t)
    if e:
        u, v = v, u
    return unchart(4-3*t, mod(-a for a in u), mod(-a for a in v), (1-e-r) % 5)


def canon(w):
    return min(w, mod(-a for a in w))


def encode(a):
    # Labels: 0=BLANK, s+1=PRESENT(s). No label is a probability.
    return ZERO if a == 0 else (a-1, (2-a) % 5)


def read(w):
    if w == ZERO:
        return 0
    denominator = sum(w) % 5
    if denominator not in (1, 4):
        raise ValueError('Outside frozen six-symbol code')
    return 1 + (w[0] * pow(denominator, -1, 5)) % 5


def pair(x):
    _, u, v, _ = chart(x)
    return read(u), read(v)


def val(a):
    return 0 if a == 0 else a-1


def theta(n):
    return n.bit_count() % 2


def main():
    details = {'raw_transfer_witnesses': [], 'reuse_witnesses': [], 'clock_runs': []}
    centers = []
    for p in product(range(5), repeat=4):
        x = p + (0, 0)
        if all(gen(i, x)[:4] == p for i in (1, 3, 4)):
            centers.append(p)
    check(centers == [CENTER], 'unique common piston center')
    states = list(product(range(5), repeat=6))
    sync = [x for x in states if z(x) in (1, 4)]
    check(len(sync) == 6250, 'synchronized carrier')
    phase_images = {}
    for x in sync:
        phase, u, v, r = chart(x)
        check(unchart(phase, u, v, r) == x, 'chart inverse')
        for t in (0, 1):
            y = step(t, x)
            check(y == expected(t, x), 'full native normal form')
            e = exchange(phase, t)
            check(((z(x)+2*t) % 5 == 1) == bool(e), 'actual b selection')
            _, un, vn, _ = chart(y)
            check(mod(a+b for a,b in zip(un,vn)) == mod(-a-b for a,b in zip(u,v)),
                  'sum mode')
            check(mod(a-b for a,b in zip(un,vn)) ==
                  mod((1 if e else -1)*(a-b) for a,b in zip(u,v)), 'difference mode')
            phase_images.setdefault((phase, t), set()).add(y)
    for key, image in phase_images.items():
        check(len(image) == 3125, 'known-phase bijection')
        check({z(x) for x in image} == {4-3*key[1]}, 'output phase')

    vectors = list(product(range(5), repeat=2))
    check(len({canon(w) for w in vectors}) == 13, 'local sign classes')
    code = sorted({ZERO} | {mod(sign*a for a in encode(label))
                           for label in range(1,6) for sign in (-1,1)})
    check(len(code) == 11, 'code representatives')
    check(set(map(read, code)) == set(range(6)), 'six exact code labels')
    code_states = 0
    for phase,u,v,r in product((1,4), code, code, range(5)):
        x = unchart(phase,u,v,r)
        a,b = pair(x)
        for t in (0,1):
            e = exchange(phase,t)
            y = step(t,x)
            an,bn = pair(y)
            check((an,bn) == ((b,a) if e else (a,b)), 'message exchange')
            check((int(bn!=0)-int(b!=0)) == e*(int(a!=0)-int(b!=0)), 'occupancy current')
            check((val(bn)-val(b)) % 5 == e*(val(a)-val(b)) % 5, 'numeric current')
            check(Counter((a,b)) == Counter((an,bn)), 'inventory conservation')
            transported_before = (b,a) if phase==1 else (a,b)
            transported_after = (bn,an) if z(y)==1 else (an,bn)
            check(transported_after == transported_before, 'comoving packet invariant')
            check(not (z(x) not in (1,4) and z(y) in (1,4)), 'no new transient commit')
        code_states += 1
    check(code_states == 1210, 'full code carrier size')

    # Fixed raw receiver and q,r, source varied only inside its own piston pair.
    dependency_rows = []
    for phase,t,direction,receiver in product((1,4),(0,1),(0,1),range(6)):
        inputs, outputs = [], []
        for s in range(5):
            a,b = (s+1,receiver) if direction==0 else (receiver,s+1)
            x = unchart(phase,encode(a),encode(b),0)
            y = step(t,x)
            inputs.append(x)
            outputs.append(y)
        held_indices = (2,3,4,5) if direction==0 else (0,1,4,5)
        check(len({tuple(x[i] for i in held_indices) for x in inputs})==1,
              'raw receiver and bus independent of payload')
        e = exchange(phase,t)
        receiver_index = 1 if direction==0 else 0
        seen = [pair(y)[receiver_index] for y in outputs]
        check(seen == (list(range(1,6)) if e else [receiver]*5), 'five-valued dependency')
        dependency_rows.append([phase,t,direction,receiver,len(set(seen))])
    for s in range(5):
        x = mod((1+s,4-s,4,2,0,0))
        y = step(0,x)
        check(y == mod((1,3,4-s,1+s,0,0)), 'literal transfer table')
        check(pair(y) == (0,s+1), 'blank to present including zero')
        details['raw_transfer_witnesses'].append({'s':s,'input':x,'output':y})

    # Exhaust every frozen short native word and code-label pair.
    word_cases = 0
    for length in range(9):
        for word in product((0,1),repeat=length):
            for phase,a,b in product((1,4),range(6),range(6)):
                u,v = encode(a),encode(b)
                x = unchart(phase,u,v,0)
                for t in word:
                    x = step(t,x)
                _,un,vn,_ = chart(x)
                should_swap = bool(length and ((phase==1) ^ bool(word[-1])))
                pu,pv = (v,u) if should_swap else (u,v)
                sign = -1 if length % 2 else 1
                check((un,vn)==(mod(sign*c for c in pu),mod(sign*c for c in pv)),
                      'all-word piston endpoint')
                check(pair(x)==((b,a) if should_swap else (a,b)), 'all-word message endpoint')
                word_cases += 1

    # Phase starts are mathematical preparations, not a physical preparation law.
    all_gaps = set()
    clock_cases = 0
    for origin,a,b in product(range(128),range(6),range(6)):
        phase = 1 if origin==0 else 4-3*theta(origin-1)
        x = unchart(phase,encode(a),encode(b),0)
        exchange_bits, pairs, fills, removes = [],[],[],[]
        contact_times = []
        transported = (b,a) if phase==1 else (a,b)
        for j in range(64):
            n,t = origin+j,theta(origin+j)
            before = pair(x)
            e = exchange(z(x),t)
            y = step(t,x)
            after = pair(y)
            check(after==((before[1],before[0]) if e else before), 'actual-clock exchange')
            check(((after[1],after[0]) if z(y)==1 else after)==transported,
                  'actual-clock no scattering')
            if n>0:
                check(e==(theta(n-1)^t), 'clock owns contact schedule')
            if e:
                contact_times.append(j)
            exchange_bits.append(str(e))
            pairs.append(DIGITS[6*after[0]+after[1]])
            fills.append(str(int(before[1]==0 and after[1]!=0)))
            removes.append(str(int(before[1]!=0 and after[1]==0)))
            x = y
        gaps = [v-u for u,v in zip(contact_times,contact_times[1:])]
        check(bool(gaps) and set(gaps)<= {1,2}, 'one-or-two tick exchange gaps')
        all_gaps.update(gaps)
        details['clock_runs'].append([origin,a,b,''.join(exchange_bits),''.join(pairs),
                                      ''.join(fills),''.join(removes)])
        clock_cases += 1
    for a,b in ((1,0),(0,1),(2,3),(2,2)):
        x = unchart(1,encode(a),encode(b),0)
        rows = [{'n':0,'state':x,'labels':pair(x)}]
        for n in range(8):
            x = step(theta(n),x)
            rows.append({'n':n+1,'state':x,'labels':pair(x)})
        check(Counter(pair(x))==Counter((a,b)), 'reuse inventory')
        details['reuse_witnesses'].append(rows)
    # s=t=1 cannot become a local sum 2 in this fixed output alphabet.
    equal = unchart(1,encode(2),encode(2),0)
    for n in range(64):
        equal=step(theta(n),equal)
        check(pair(equal)==(2,2), 'fixed-label arithmetic nonclaim')

    common={'center':list(CENTER),'sync_states':len(sync),'code_states':code_states,
            'local_sign_classes':13,'code_labels':6,
            'phase_table':[[phase,t,exchange(phase,t),4-3*t] for phase,t in product((1,4),(0,1))],
            'raw_transfer':details['raw_transfer_witnesses'], 'dependency_rows':dependency_rows}
    details.update(common=common,word_cases=word_cases,clock_cases=clock_cases,
                   exchange_gaps=sorted(all_gaps),checks=COUNT)
    Path('DETAILS.json').write_text(json.dumps(details,sort_keys=True,separators=(',',':'))+'\n')
    Path('COMMON.json').write_text(json.dumps(common,sort_keys=True,indent=2)+'\n')
    print('CENTER 1 3 4 2; full synchronized states',len(sync))
    print('NATIVE exchange law on both controls; code states',code_states)
    print('FIXED-RAW-RECEIVER five-valued signal in BOTH directions')
    print('ZERO payload remains distinct from BLANK; inventory conserved')
    print('WORDS',word_cases,'CLOCK CASES',clock_cases,'EXCHANGE GAPS',sorted(all_gaps))
    print('PURE TRANSPORT: packet-labelled pair invariant; no fresh packet or scattering')
    print('EXACT ASSERTIONS',COUNT)
    print('NON-CANONICAL L1; physical interaction NOT PROVIDED')


if __name__ == '__main__':
    main()
