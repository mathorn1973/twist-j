#!/usr/bin/env python3
"""NON-CANONICAL bounded search with a funded active receiver at x=0."""
from pathlib import Path
import itertools
import json
import search_vertical as s

base_prepare = s.prepare
current_material = None


def prepare(d,k,modes,values):
    field = [list(cell) for cell in base_prepare(d,k,modes,values)]
    a, orientation = current_material
    field[2][0:2] = [a,s.c.neg(a)]
    field[3][0:2] = [s.c.scale(orientation,a),s.c.scale(-orientation,a)]
    return s.c.freeze(field)


def main():
    global current_material
    s.prepare = prepare
    bases = [('one',s.c.ONE),('J',s.c.J),('I',s.c.INVJ)]
    words = [(name,m,s.c.mul(b,s.ROOTS[m])) for name,b in bases for m in range(5)]
    result={'status':'NON-CANONICAL bounded search','horizon':1560,'candidates':0,'ticks':0,'source_returns':[],'disjoint_records':[]}
    for an,am,a in words:
        for orientation,(vn,vm,v),mode in itertools.product((-1,1),words,(-1,1)):
            current_material=(a,orientation)
            r=s.run_candidate((mode,1),(v,s.c.neg(s.c.j)),1560,True)
            key={'material':[an,am,orientation],'reference':[vn,vm,mode]}
            result['candidates']+=1
            result['ticks']+=r['ticks']
            if r['tested_inputs']==30 and r['common']:
                result['source_returns'].append({**key,**r})
            if r.get('witnesses'):
                result['disjoint_records'].append({**key,**r})
        print(json.dumps({k:v if not isinstance(v,list) else len(v) for k,v in result.items()}),flush=True)
    Path(__file__).with_name('active-receiver-search.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')


if __name__ == '__main__':
    main()
