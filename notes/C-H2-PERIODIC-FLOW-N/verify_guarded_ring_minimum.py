#!/usr/bin/env python3
"""NON-CANONICAL candidate-C, exposed Q<=16 audit of a zero-sum guarded ring.

Material is zero, all other rails/sites are zero, and actual C admission guards
are retained. The complete matching bit is retained. No always-admitted
assumption is made. This is not a census of general H3 fields.

For z in the canonical four-coefficient basis, q(z)>=5*z_i^2/4.
Thus q(z)<=16 implies |z_i|<=3. This exact bound makes the search complete.
"""

from collections import Counter, defaultdict
from itertools import product
import json

import verify_c_ring as c


def two_ticks(initial):
    state = list(initial)
    transfers_h = [c.Z]*4
    all_admitted = True
    for parity in (0,1):
        for source in (parity,parity+2):
            target = (source+1)%4
            old_a,old_b = state[source],state[target]
            a,b,admitted = c.rotate_pair(old_a,old_b)
            all_admitted &= admitted
            change_h = c.sub(c.h(b),c.h(old_b))
            assert c.sub(c.h(a),c.h(old_a)) == c.neg(change_h)
            assert c.add(a,b)==c.add(old_a,old_b)
            assert (c.q(b)-c.q(old_b)) % 5 == 0
            state[source],state[target] = a,b
            transfers_h[source] = change_h
    return tuple(state),transfers_h,all_admitted


def rows(counter):
    return [{'Q':key[0],'period':key[1],'cycles':count}
            for key,count in sorted(counter.items())]


def main():
    bound = 16
    words = [tuple(a)+(0,) for a in product(range(-3,4),repeat=4)
             if c.q(tuple(a)+(0,))<=bound]
    assert len(words)==431
    pairs = defaultdict(list)
    for a,b in product(words,repeat=2):
        energy = c.q(a)+c.q(b)
        if energy<=bound:
            pairs[c.add(a,b)].append((a,b,energy))
    states = set()
    for total,first in pairs.items():
        for a,b,e in first:
            for u,v,f in pairs[c.neg(total)]:
                if e+f<=bound:
                    states.add((a,b,u,v))
    assert len(states)==71131
    ordered_states = sorted(states)
    remaining = set(states)
    cycle_counts = Counter()
    scalar_nonzero = Counter()
    hermitian_nonzero = Counter()
    least_witness = None
    native_ticks = 0
    for initial in ordered_states:
        if initial not in remaining:
            continue
        state = initial
        period = 0
        currents = [c.Z]*4
        all_admitted = True
        while True:
            assert state in remaining
            remaining.remove(state)
            state,changes,admitted = two_ticks(state)
            currents = [c.add(a,b) for a,b in zip(currents,changes)]
            all_admitted &= admitted
            period += 2
            native_ticks += 2
            if state==initial:
                break
        account = sum(c.q(word) for word in initial)
        assert len(set(currents))==1,('local Hermitian continuity',account,period)
        cycle_counts[(account,period)] += 1
        winding_h = currents[0]
        assert c.trace(winding_h)%2==0
        winding_q = c.trace(winding_h)//2
        if winding_h != c.Z:
            hermitian_nonzero[(account,period)] += 1
            assert all_admitted
        if winding_q:
            scalar_nonzero[(account,period)] += 1
            assert all_admitted
            if least_witness is None or account<least_witness['Q']:
                least_witness = {
                    'field':initial,
                    'matching_bit':0,
                    'Q':account,
                    'period':period,
                    'per_bond_H':winding_h,
                    'per_bond_Q':winding_q,
                }
    assert not remaining
    assert scalar_nonzero == {(16,10):8}
    assert hermitian_nonzero == {(16,10):16}
    assert sum(cycle_counts.values())==64323
    assert sum(v for (q,p),v in cycle_counts.items() if p==2)==62621
    assert sum(v for (q,p),v in cycle_counts.items() if p==10)==1702
    assert native_ticks==142262
    # Every p=0 field accounts for one two-tick segment. Together these
    # cycles exhaust all complete states, including the p=1 halves.
    assert sum((p//2)*n for (q,p),n in cycle_counts.items())==len(states)
    print(json.dumps({
        'status':'NON-CANONICAL candidate-C; result-exposed complete finite audit, not general H3 minimum',
        'class':'one four-site material-zero C ring; sum of all four O words zero; all admission guards retained',
        'complete_initial_states_at_matching_bit_zero':len(states),
        'complete_states_including_both_matching_bits':2*len(states),
        'word_count_with_q_at_most_16':len(words),
        'exact_coefficient_bound':3,
        'native_ticks_audited':native_ticks,
        'cycle_counts':rows(cycle_counts),
        'nonzero_scalar_current_cycles':rows(scalar_nonzero),
        'nonzero_Hermitian_current_cycles':rows(hermitian_nonzero),
        'sharp_minimum_Q_for_nonzero_scalar_current_in_class':16,
        'all_nonzero_scalar_minimum_cycles_are_always_admitted':True,
        'least_witness':least_witness,
    },sort_keys=True,separators=(',',':')))
    print('GUARDED FOUR RING MINIMUM PASS')


if __name__=='__main__':
    main()
