#!/usr/bin/env python3
"""Declared follow-up after the preserved 1..30 initial-bit audit.

Purpose: decide repeatability of all 50 unchanged Q34 preparations. Run only
until each first complete return, ceiling 1000. No geometry, port, preparation,
law, previous output, or previous 30-tick test is changed.
"""
import hashlib,json,math
from pathlib import Path
import trace_h3 as a
from verify_control import phase_reader

HERE=Path(__file__).resolve().parent
frozen={}
for manifest in ('SHA256SUMS','INITIAL-BIT-30-FROZEN.sha256'):
    for line in (HERE/manifest).read_text().splitlines():
        expected,name=line.split('  ')
        actual=hashlib.sha256((HERE/name).read_bytes()).hexdigest()
        assert actual==expected,(name,actual,expected)
        frozen[name]=actual

old=json.loads((HERE/'INITIAL-BIT-RESULTS.json').read_text())
assert old['window']==[1,30] and old['cases']==50
# A common equality decoder is weaker than a common literal two-symbol code.
# This analysis reads the frozen old trajectories without overwriting them.
common_equality_times=[]
for t in range(1,31):
    yes={tuple(r['recipient_words_ticks_1_to_30'][t-1]) for r in old['rows'] if r['reference']==r['data']}
    no={tuple(r['recipient_words_ticks_1_to_30'][t-1]) for r in old['rows'] if r['reference']!=r['data']}
    if len(yes)==1 and yes.isdisjoint(no):
        common_equality_times.append({'tick':t,'equal_word':next(iter(yes)),
                                      'unequal_words':sorted(no)})
assert common_equality_times and common_equality_times[0]['tick']==10

CEILING=1000
rows=[]
for bit in (0,1):
    for reference in range(5):
        for data in range(5):
            initial,_=phase_reader(reference,data)
            field,p=initial,bit
            period=None
            observed10=None
            digest=hashlib.sha256()
            account=a.accounts(initial)
            for tick in range(1,CEILING+1):
                field,p,mid,tags,flags,flow=a.step(field,p)
                assert a.accounts(mid)==a.accounts(field)==account
                digest.update(json.dumps([tick,p,mid,field,tags,flags],separators=(',',':')).encode())
                if tick==10:
                    observed10=field[4][3]
                    want=a.neg(a.RHO if data==reference else a.root(4 if bit==0 else 2))
                    assert observed10==want
                if tick==30 and bit==1 and reference!=data:
                    wanted=[list(c) for c in initial]
                    wanted[0][2]=a.mul(a.J,a.J)
                    wanted[3][2]=a.sub(a.ONE,a.root(2))
                    assert field==a.freeze(wanted) and p==bit
                if (field,p)==(initial,bit):
                    period=tick
                    break
            rows.append({'initial_bit':bit,'reference':reference,'data':data,
                         'first_complete_return':period,'executed_ticks':tick,
                         'recipient_at_10':observed10,
                         'Q':account[3],'whole_C_B_history_sha256':digest.hexdigest()})

known=[r['first_complete_return'] for r in rows if r['first_complete_return'] is not None]
unknown=[(r['initial_bit'],r['reference'],r['data']) for r in rows if r['first_complete_return'] is None]
common_period=math.lcm(*known) if not unknown else None
groups=[]
for bit in (0,1):
    for equal in (True,False):
        selected=[r for r in rows if r['initial_bit']==bit and (r['reference']==r['data'])==equal]
        groups.append({'initial_bit':bit,'equal':equal,'cases':len(selected),
                       'periods':sorted({r['first_complete_return'] for r in selected},key=lambda x:-1 if x is None else x)})
print(json.dumps({'status':'PASS','scope':'separate declared return follow-up; previous output preserved',
    'purpose':'repeatability for both unchanged initial bits','return_ceiling':CEILING,
    'unchanged_prior_files':frozen,'cases':len(rows),'groups':groups,
    'bounded_unknown_inputs':unknown,'common_full_return_multiple':common_period,
    'common_equality_decoder_from_preserved_30_tick_data':common_equality_times,
    'claim':'At tick 10 equality iff CORR(1,0)=-rho, independent of initial bit; a three-word code.',
    'rows':rows},sort_keys=True,indent=2))
