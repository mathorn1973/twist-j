#!/usr/bin/env python3
"""Narrow exact audit: unchanged Q34 phase reader, both initial bits.

NON-CANONICAL. Test window fixed here to ticks 1..30. The fixed output is
CORR(1,0), never a state-selected port. Tests all 25 reference/data pairs at
each bit, preserves the earlier frozen files, and searches only the stated
window for a common literal two-word code or its exchange.
"""
import hashlib,json
from pathlib import Path
import trace_h3 as a
from verify_control import phase_reader

HERE=Path(__file__).resolve().parent
frozen={}
for line in (HERE/'SHA256SUMS').read_text().splitlines():
    expected,name=line.split('  ')
    actual=hashlib.sha256((HERE/name).read_bytes()).hexdigest()
    assert actual==expected,(name,actual,expected)
    frozen[name]=actual

WINDOW=30
rows=[]
by_bit={p:[{True:set(),False:set()} for _ in range(WINDOW)] for p in (0,1)}
for bit in (0,1):
    for reference in range(5):
        for data in range(5):
            initial,_=phase_reader(reference,data)
            field,p=initial,bit
            first_return=None
            records=[]
            digest=hashlib.sha256()
            account=a.accounts(initial)
            assert account[3]==34
            for tick in range(1,WINDOW+1):
                field,p,mid,tags,flags,flow=a.step(field,p)
                assert a.accounts(mid)==a.accounts(field)==account
                records.append(field[4][3])
                by_bit[bit][tick-1][reference==data].add(field[4][3])
                digest.update(json.dumps([tick,p,mid,field,tags,flags],separators=(',',':')).encode())
                if first_return is None and (field,p)==(initial,bit): first_return=tick
            rows.append({'initial_bit':bit,'reference':reference,'data':data,
                         'Q':account[3],'first_complete_return_in_window':first_return,
                         'complete_return_at_30':(field,p)==(initial,bit),
                         'recipient_words_ticks_1_to_30':records,
                         'whole_C_B_history_sha256':digest.hexdigest()})

calibrations=[]
common=[];swapped=[];original_pair=[]
known=(a.neg(a.RHO),a.neg(a.root(2)))
for tick in range(1,WINDOW+1):
    codes=[]
    for bit in (0,1):
        group=by_bit[bit][tick-1]
        code=tuple(next(iter(group[x])) for x in (True,False)) if all(len(group[x])==1 for x in (True,False)) else None
        codes.append(code)
    readable=[code is not None and code[0]!=code[1] for code in codes]
    same=all(readable) and codes[0]==codes[1]
    exchange=all(readable) and codes[0]==tuple(reversed(codes[1]))
    if same: common.append(tick)
    if exchange: swapped.append(tick)
    if same and codes[0]==known: original_pair.append(tick)
    calibrations.append({'tick':tick,'ordered_equal_unequal_codes':codes,
                         'readable_by_bit':readable,'same_code_both_bits':same,
                         'exchanged_code_between_bits':exchange})

# Earlier claimed p=0 result must still hold, but no p=1 result is assumed.
assert all(row['first_complete_return_in_window']==30 for row in rows if row['initial_bit']==0)
assert calibrations[1]['ordered_equal_unequal_codes'][0]==known
print(json.dumps({'status':'PASS','meaning':'exact bounded outcome, not assumed positive closure',
    'unchanged_prior_files':frozen,'window':[1,WINDOW],'fixed_recipient':[1,0,'CORR'],
    'cases':len(rows),'same_code_ticks':common,'exchanged_code_ticks':swapped,
    'same_original_minus_rho_minus_rho2_code_ticks':original_pair,
    'periods_by_initial_bit':{str(p):sorted({row['first_complete_return_in_window']
        for row in rows if row['initial_bit']==p},key=lambda x:-1 if x is None else x) for p in (0,1)},
    'calibrations':calibrations,'rows':rows},sort_keys=True,indent=2))
