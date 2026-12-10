#!/usr/bin/env python3
"""Preserved exploratory negative scan of twenty native receiver variants.

Result-exposed; ceiling 1000 is a search bound, not an all-apparatus theorem.
Only the fixed H3 tick is executed. All forty tested paths have a ready hit.
"""
import itertools,json
import trace_h3 as a

rows=[]
for name,D in (('J',a.J),('I',a.I)):
    for neighbor,clock_phase in itertools.product((1,3),range(5)):
        for data in (0,1):
            f=a.blank(2,4);u=a.jp(data);v=a.neg(a.ONE)
            f[0]=[u,a.neg(u),a.sc(2,a.J),a.ZERO]
            f[1]=[v,v,a.sc(2,a.J),a.ZERO]
            f[4]=[D,a.neg(D),a.root(clock_phase),a.neg(a.RHO)]
            f[4+neighbor]=[a.neg(D),D,a.ZERO,a.ZERO]
            initial=a.freeze(f);field=initial;p=0;found=None
            for tick in range(1,1001):
                field,p,*_=a.step(field,p)
                restored=not p and all(field[s][r]==initial[s][r]
                    for s in range(8) for r in range(4)
                    if not(s in (4,4+neighbor) and r<2))
                if restored:
                    for exponent in range(5):
                        m=a.mul(a.jp(exponent),D)
                        if field[4][:2]==(m,a.neg(m)) and field[4+neighbor][:2]==(a.neg(m),m):
                            found=[tick,exponent]
                    if found: break
            assert found is not None and found[1]==0
            rows.append({'material':name,'neighbor_row':neighbor,
                         'clock_rho_phase':clock_phase,'data_phase':data,
                         'first_ready':found[0],'net_material_j_advance':found[1]})
print(json.dumps({'status':'PASS','meaning':'all40 tested ready returns erase net receiver phase',
                  'search_limit':1000,'rows':rows},sort_keys=True,indent=2))
