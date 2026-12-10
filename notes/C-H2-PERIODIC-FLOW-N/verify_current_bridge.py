#!/usr/bin/env python3
"""NON-CANONICAL: six actual H3 currents read the complete period Maxwell flow.

Exploratory exact proof audit, not a preregistered public gate. All 64 O words
and the matching bit are retained. The mathematical reader is signed and
spatially supplied; no physical local-energy identification is asserted.
"""

import argparse
import hashlib
import json
from fractions import Fraction as Q
from itertools import combinations

import exact_model as m


PAIRS = ((0,1),(0,2),(1,2))
KAPPA = (m.JJ, m.scale(-1,m.JROOT))
DELTA = (m.minus(m.RHO,m.bar(m.RHO)),
         m.minus(m.rp(m.RHO,2),m.bar(m.rp(m.RHO,2))))


def build_model():
    assert m.mm(m.D,m.D3) == [[0]*5 for _ in range(6)]
    a = [[0]*6+row for row in m.D]
    a += [[-x for x in row]+[0]*10 for row in m.tr(m.D)]
    t = m.mm(m.inv(m.ma(m.eye(16),a,-1)),m.ma(m.eye(16),a))
    p = m.integers(m.tr([m.mv(m.power(t,3*k),[4*int(i == row) for row in range(16)])
                        for i in range(3) for k in range(4)]))
    left = [row+[Q(0)]*4 for row in m.inv(p[:12])]
    encoder = m.integers(m.ms(4,left))
    assert m.mm(left,p) == m.eye(12)
    constraints = [[0]*6+row for row in m.tr(m.D3)]
    assert m.mm(constraints,p) == [[0]*12 for _ in range(5)]
    d3_minor = [row[:4] for row in m.D3[:4]]
    assert m.mm(m.inv(d3_minor),d3_minor) == m.eye(4)
    assert m.mm(t,p) == m.mm(p,m.block3(m.representation(m.RHO)))
    return t,p,encoder


def split(v):
    assert len(v) == 12 and all(type(x) is int for x in v)
    return [tuple(v[i:i+4]) for i in range(0,12,4)]


def trace_coordinates(words):
    return [m.trace(m.prod(delta,m.prod(words[i],m.bar(words[j]))))
            for i,j in PAIRS for delta in DELTA]


def pairs_of_amplitudes(words):
    return [(m.prod(kappa,words[i]),words[j])
            for i,j in PAIRS for kappa in KAPPA]


def profile(a,b):
    return (m.plus(a,b),m.minus(a,b),m.scale(-1,m.plus(a,b)),m.minus(b,a))


def channel_slots(channel):
    # Four horizontal CORR rows, then two vertical CLK columns.
    if channel < 4:
        return 3, tuple(4*x+channel for x in range(4))
    x = channel-4
    return 2, tuple(4*x+y for y in range(4))


def prepare(words):
    field = m.blank(4,4)
    for channel,(a,b) in enumerate(pairs_of_amplitudes(words)):
        rail,sites = channel_slots(channel)
        for site,value in zip(sites,profile(a,b)):
            assert field[site][rail] == m.ZERO
            field[site][rail] = value
    return m.freeze(field)


def form_account(words):
    h = m.ZERO
    for a,b in pairs_of_amplitudes(words):
        h = m.plus(h,m.scale(4,m.plus(m.herm(a),m.herm(b))))
    return m.ZERO,m.ZERO,h,m.trace(h)//2


def flow_hash_update(digest,field,p,c,tags,events):
    payload=(field,p,c,tags,events)
    digest.update(json.dumps(payload,separators=(',',':')).encode('ascii'))
    digest.update(b'\n')


def native_audit(words,retain=False):
    start = prepare(words)
    field,p = start,0
    expected_account = form_account(words)
    assert m.account(start) == expected_account
    stock = expected_account[-1]
    closed_current = {}
    history = []
    digest = hashlib.sha256()
    cumulative = {}
    changes = 0
    for step in range(10):
        if step % 2 == 0:
            predicted=prepare([m.prod(m.rp(m.RHO,step//2),word) for word in words])
            assert (field,p) == (predicted,0)
        before=field
        field,p,c,tags,events=m.tick(field,p,4,4)
        assert len(events) == 32 and tags == (0,)*16
        assert all(event[3] for event in events), 'a C contact refused'
        assert m.account(field) == expected_account
        for rail,source,target,admitted,dq,dh in events:
            key=(rail,source,target)
            old_q,old_h=cumulative.get(key,(0,m.ZERO))
            cumulative[key]=(old_q+dq,m.plus(old_h,dh))
            if before[source][rail] != c[source][rail]:
                changes += 1
        flow_hash_update(digest,field,p,c,tags,events)
        if retain:
            history.append({'tick':step+1,'post_C':c,'post_B':field,'bit':p,
                            'B_tags':tags,'C_events':events,
                            'account':m.account(field)})
        if any(word != m.ZERO for word in words):
            assert (field,p) != (start,0) or step == 9
    assert (field,p) == (start,0)
    reader=[]
    for channel,(a,b) in enumerate(pairs_of_amplitudes(words)):
        rail,sites=channel_slots(channel)
        z=m.prod(a,m.bar(b))
        expected_h=m.scale(5,m.plus(
            m.prod(m.minus(m.ONE,m.bar(m.RHO)),z),
            m.prod(m.minus(m.ONE,m.RHO),m.bar(z))))
        expected_q=m.trace(expected_h)//2
        for source,target in zip(sites,sites[1:]+sites[:1]):
            assert cumulative[(rail,source,target)] == (expected_q,expected_h)
            closed_current[(rail,source,target)]=(expected_q,expected_h)
        reader.append(cumulative[(rail,sites[0],sites[1])][0])
    for key,value in cumulative.items():
        if key not in closed_current:
            assert value == (0,m.ZERO)
    assert reader == [5*x for x in trace_coordinates(words)]
    all_currents=[[list(key),value[0],value[1]] for key,value in sorted(cumulative.items())]
    currents_digest=hashlib.sha256(json.dumps(all_currents,separators=(',',':')).encode()).hexdigest()
    return {'native_current_reader':reader,'account':expected_account,
            'complete_period':10 if any(word != m.ZERO for word in words) else 2,
            'complete_trace_sha256':digest.hexdigest(),'changed_contacts':changes,
            'all_oriented_currents_sha256':currents_digest,
            **({'initial_field':start,'history':history,'all_oriented_currents':all_currents} if retain else {})}


def flatten(a):
    return [x for row in a for x in row]


def derive_reader(t,p):
    # For each pair, g_i=1,g_j=j^2 selects S_delta1=5; g_j=j selects
    # S_delta2=-5. These evaluations determine a candidate integer matrix N.
    columns=[]
    for pair_index,(i,j) in enumerate(PAIRS):
        for m_index,exponent in enumerate((2,1)):
            vector=[0]*12
            vector[4*i]=1
            vector[4*j+exponent]=1
            s=trace_coordinates(split(vector))
            expected=[0]*6
            expected[2*pair_index+m_index]=5 if m_index == 0 else -5
            assert s == expected
            f=flatten(m.incidence_flow(t,m.mv(p,vector)))
            columns.append([x if m_index == 0 else -x for x in f])
    n=m.integers(m.tr(columns))
    # Universal identity check: all coefficients of these homogeneous quadratic
    # forms, not merely a bounded collection of trajectories. The 12 basis
    # vectors and their 66 pairwise sums determine every coefficient.
    basis=m.eye(12)
    roster=basis+[[int(k == i)+int(k == j) for k in range(12)]
                 for i,j in combinations(range(12),2)]
    for vector in roster:
        s=trace_coordinates(split(vector))
        f=flatten(m.incidence_flow(t,m.mv(p,vector)))
        assert [5*x for x in f] == m.mv(n,s)
    selected=[0,1,2,3,12,15]
    minor=[n[i] for i in selected]
    assert m.mm(m.inv(minor),minor) == m.eye(6)
    return n,roster,selected,minor


def single_step_current(t,x):
    y=m.mv(t,x)
    return [[Q(m.D[i][j],2)*(x[i]+y[i])*(x[6+j]+y[6+j])
             for j in range(10)] for i in range(6)]


def audit(retain=False):
    t,p,encoder=build_model()
    assert m.prod(m.JJ,m.plus(m.RHO,m.bar(m.RHO))) == m.scale(-1,m.JROOT)
    for kappa,delta in zip(KAPPA,DELTA):
        assert m.prod(m.minus(m.ONE,m.bar(m.RHO)),kappa) == delta
    reader,quadratic_roster,selected,minor=derive_reader(t,p)
    cases=[]
    for vector in quadratic_roster:
        # This second run uses every actual H3 word/contact rather than the
        # formula for the ring currents used to construct the linear reader.
        result=native_audit(split(vector))
        got=m.mv(reader,result['native_current_reader'])
        wanted=flatten(m.incidence_flow(t,m.mv(p,vector)))
        assert got == [25*x for x in wanted]
        cases.append(result)
    native_audit([m.ZERO]*3)
    inputs={
        'original_E12':[2,0,0,0,0,0,0,0,2,0,2,2,2,2,0,0],
        'minimum_E4':[-1,0,-1,0,1,-1,-1,0,0,-1,-1,1,0,0,0,0],
    }
    witnesses={}
    for name,x in inputs.items():
        g=m.mv(encoder,x)
        assert all(type(v) is int for v in g)
        assert m.mv(p,g) == [4*v for v in x]
        result=native_audit(split(g),retain=retain)
        f=m.incidence_flow(t,x)
        assert m.mv(reader,result['native_current_reader']) == [400*v for v in flatten(f)]
        # Native ready-cut local energies are invariant, whereas at least one
        # Maxwell coordinate energy changes. No tick-wise balance is claimed.
        assert any(Q(y)*y != Q(z)*z for y,z in zip(x,m.mv(t,x)))
        coarse_current=single_step_current(t,x)
        assert any(sum(row) != 0 for row in coarse_current)
        witnesses[name]={'Maxwell_initial_state':x,'Maxwell_energy':m.energy(x),
                         'integer_native_encoding':g,'Maxwell_period_flow':f,
                         'Maxwell_first_step_current':coarse_current,**result}
    # Relative phase changes actual currents while complete native stock stays
    # equal: the two amplitudes meet in the actual native contacts.
    words_a=[m.ONE,m.ONE,m.ONE]
    words_b=[m.ONE,m.RHO,m.ONE]
    phase_a=native_audit(words_a)
    phase_b=native_audit(words_b)
    assert phase_a['account'] == phase_b['account']
    assert phase_a['native_current_reader'] != phase_b['native_current_reader']
    return {
        'status':'NON-CANONICAL exact integrated-current bridge, supplied mathematical reader',
        'source_heads':{
            '2346':'464e7af7142d40ced87e09fb61d5cb88d148f8a2',
            '2352':'1317209e2fa3a8165513d9910f866e9348dc09e6',
            '2360':'62d2bd4c75e0f9d89b1c874c96fd101e944181b7',
            '2364':'f0c81632bda48a40c921c9702d57bca8fb51dbb7'},
        'native_host':{'nx':4,'ny':4,'O_words':64,'matching_bit':1,
                       'rings':6,'potentially_nonzero_words':24,
                       'macro_ticks':2,'nonzero_complete_period':10,
                       'C_contacts_per_tick':32,'B0_per_tick':16},
        'P_flow':p,'integer_encoder':encoder,
        'delta_basis':DELTA,'kappa_inputs':KAPPA,'amplitude_pairs':PAIRS,
        'flow_integer_reader_N':reader,
        'reader_equations':['F(Pg)=N S(g)/5=N J_native(g)/25',
                            'g=4Lx; x=Pg/4; F(x)=N J_native(g)/400'],
        'selected_flow_entries':selected,'selected_integer_minor':minor,
        'quadratic_coefficient_cases':len(quadratic_roster),
        'full_native_ticks_on_quadratic_basis':10*len(quadratic_roster),
        'basis_trace_digest':hashlib.sha256(''.join(x['complete_trace_sha256'] for x in cases).encode()).hexdigest(),
        'general_account':{
            'M':'0','R':'0',
            'H':'8(3-phi)h(g0)+4(5-phi)h(g1)+16h(g2)',
            'Q':'8q(Jg0)+8q(g0)+4q(Jg1)+12q(g1)+16q(g2)'},
        'equal_stock_phase_comparison':{'first':phase_a,'second':phase_b},
        'witnesses':witnesses,
        'limits':['The equation concerns the integrated incidence flow over a complete period.',
                  'The fixed signed reader is not a cell-by-cell spatial identification.',
                  'At every ready cut each native word has unchanged h and q; target node energies generally change.',
                  'The integer encoding is supplied, with all duplicate data explicitly paid; no native preparer is supplied.',
                  'No physical Maxwell energy or Poincare-space selection is asserted.'],
    }


def serialize(v):
    if isinstance(v,Q):
        return int(v) if v.denominator == 1 else str(v)
    if isinstance(v,dict):
        return {key:serialize(value) for key,value in v.items()}
    if isinstance(v,(tuple,list)):
        return [serialize(x) for x in v]
    return v


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true',help='Print all witness fields and contact events; all checks also run without this flag.')
    args=parser.parse_args()
    print(json.dumps(serialize(audit(retain=args.full)),sort_keys=True,indent=2))
