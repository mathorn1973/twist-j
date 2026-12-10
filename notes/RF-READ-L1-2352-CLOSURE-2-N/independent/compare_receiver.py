#!/usr/bin/env python3
"""Post-completion comparison of two integer receiver implementations."""
from pathlib import Path
from hashlib import sha256
import json

here=Path(__file__).resolve().parent
candidate=here.parent/'native'
if not candidate.is_dir(): candidate=here.parent/'native-search'
manifest=json.loads((here/'INDEPENDENT-FREEZE.json').read_text())
for name,metadata in manifest['files'].items():
    raw=(here/name).read_bytes()
    assert len(raw)==metadata['bytes'] and sha256(raw).hexdigest()==metadata['sha256']
primary=json.loads((candidate/'prepared-results.json').read_text())
second=json.loads((here/'independent-receiver-results.json').read_text())
names={'ONE':'1','J2':'J2','INVJ2':'I2'}
lookup={(r['family'],r['k'],r['p']):r for r in second['inputs']}

def trace_basis(a):
    c=[0]*5
    for k,value in zip((0,3,1,4),a): c[k]+=value
    total=sum(c)
    return [5*x-total for x in c]

seen=set()
for row in primary['rows']:
    f=names[row['family']]
    key=(f,row['k'],row['initial_bit'])
    r=lookup[key]
    identity=(*key,*row['memory'])
    assert identity not in seen; seen.add(identity)
    assert row['memory_delta']==r['memory_shift']
    assert row['initial_account'][3]==r['Q']
    assert row['initial_account'][0]==row['initial_account'][1]==[0]*4
    assert row['current_Q_312']==r['row0_currents']
    assert all(trace_basis(h)==r['H_current_five_trace'] for h in row['current_H_312'])
    assert row['least_complete_period']==r['first_full_return_within_312']
    assert [row['counts']['B'+str(k)] for k in range(3)]==r['B_counts']
    assert row['negative_target_and_actual']==(r['row0_currents'][0]<0)
    assert row['vertical_Q_312']==[0,0] and r['row1_currents']==[0]*4
assert len(seen)==primary['cases']==second['input_count']==750
print(json.dumps({'status':'PASS','compared_cases':750,'primary_native_ticks':234000,'second_native_ticks':second['native_ticks'],'compared':['all memory shifts','all Q accounts','all four scalar currents','all four Hermitian currents after exact basis conversion','B branch counts','least complete periods','direction classification'],'all_intermediate_transcripts_cross_compared':False,'scope':'Each engine separately audited native ticks, full target states, accounts and inverses. This post-completion script compares stored summaries; it does not rerun or compare every trajectory byte.','primary_result_sha256':sha256((candidate/'prepared-results.json').read_bytes()).hexdigest(),'second_result_sha256':sha256((here/'independent-receiver-results.json').read_bytes()).hexdigest()},sort_keys=True,indent=2))
