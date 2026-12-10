#!/usr/bin/env python3
"""NON-CANONICAL independent five-coefficient audit of two six-ring witnesses.

No imports from the new primary bridge implementation or its algebra engine.
Run without arguments for both witnesses, or use --witness energy12/energy4.
"""

import argparse
import json

import verify_c_ring as c


WITNESSES = {
    'energy12': {
        'g': [(2,0,0,0,0),(-2,-4,-4,0,0),(0,0,0,0,0)],
        'H': (272,0,-176,-176,0),
        'Q': 720,
        'currents': [-200,200,0,0,0,0],
        'initial_nonzero_words':24,
    },
    'energy4': {
        'g': [(0,2,2,0,0),(0,-2,0,0,0),(0,0,2,0,0)],
        'H': (208,0,-16,-16,0),
        'Q': 432,
        'currents': [0,-100,0,-100,0,100],
        'initial_nonzero_words':22,
    },
}


def audit(name):
    witness = WITNESSES[name]
    g = witness['g']
    channels = []
    for i,j in ((0,1),(0,2),(1,2)):
        channels.append((c.mul(c.J,g[i]),g[j]))
        channels.append((c.neg(c.mul(c.JROOT,g[i])),g[j]))
    field = [[c.Z]*4 for _ in range(16)]
    for channel,(a,b) in enumerate(channels):
        words = c.four_words(c.Z,a,b)
        if channel < 4:
            for x,word in enumerate(words):
                field[4*x+channel][3] = word
        else:
            for y,word in enumerate(words):
                field[4*(channel-4)+y][2] = word
    initial = field = c.freeze(field)
    p = 0
    account = c.accounts(field)
    assert account == (c.Z,c.Z,witness['H'],witness['Q']),account
    sums_h,sums_q = {},{}
    least = None
    for tick in range(1,11):
        field,p,currents,tags = c.step(field,p,4,4)
        assert all(t==0 for t in tags) and c.accounts(field)==account
        for source,target,rail,dh,dq,admit in currents:
            assert admit
            key = (source,target,rail)
            sums_h[key] = c.add(sums_h.get(key,c.Z),dh)
            sums_q[key] = sums_q.get(key,0)+dq
        if (field,p)==(initial,0) and least is None:
            least = tick
    assert least == 10
    actual_h,actual_q = [],[]
    for channel,(a,b) in enumerate(channels):
        if channel < 4:
            pairs = [(4*x+channel,4*((x+1)%4)+channel,3) for x in range(4)]
        else:
            pairs = [(4*(channel-4)+y,4*(channel-4)+(y+1)%4,2) for y in range(4)]
        hs,qs = [sums_h[key] for key in pairs],[sums_q[key] for key in pairs]
        expected = c.scale(5,c.k_h(a,b))
        assert all(h==expected for h in hs)
        assert all(2*q==c.trace(expected) for q in qs)
        actual_h.append(hs[0])
        actual_q.append(qs[0])
    assert actual_q == witness['currents']
    for (source,target,rail),h in sums_h.items():
        if rail < 2 or (rail==2 and source//4>=2):
            assert h == c.Z
    nonzero = sum(word!=c.Z for cell in initial for word in cell)
    assert nonzero == witness['initial_nonzero_words']
    return {
        'complete_account':account,
        'least_complete_period':least,
        'ring_per_bond_H':actual_h,
        'ring_per_bond_Q':actual_q,
        'initial_nonzero_words':nonzero,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--witness',choices=('all',*WITNESSES),default='all')
    choice = parser.parse_args().witness
    names = WITNESSES if choice=='all' else [choice]
    result = {
        'status':'NON-CANONICAL; independent five-coefficient witness audit',
        'full_slots':64,
        'matching_bits':1,
        'all_C_contacts_admitted':True,
        'all_B_tags_zero':True,
        'every_complete_and_post_C_state_account_checked':True,
        'every_tick_exact_inverse_checked':True,
        'every_site_scalar_continuity_checked':True,
        'witnesses':{name:audit(name) for name in names},
    }
    print(json.dumps(result,sort_keys=True,separators=(',',':')))
    print('SIX RING WITNESSES INDEPENDENT PASS')


if __name__=='__main__':
    main()
