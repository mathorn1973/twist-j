#!/usr/bin/env python3
"""NON-CANONICAL finite search: literal H3 vertical radiation receiver.

Every added word is the same for all source inputs. No intervention occurs
between native ticks. An exact-source ready return is a search predicate,
not an extra update. This is exploratory, not a preregistered probe.
"""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import itertools
import json

SOURCE = Path(__file__).with_name('source_core.py')
assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == '72e6bda7a614db95d0e8e6af749be5f2ce0625bec7ab08b6f3c76fb76d095199'
spec = importlib.util.spec_from_file_location('pinned_h3', SOURCE)
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)

ROOTS = [c.power(c.j, n) for n in range(5)]
FAMILIES = [('1', c.ONE), ('J2', c.mul(c.J, c.J)), ('I2', c.mul(c.INVJ, c.INVJ))]
SRC = tuple(4*x+y for x in range(4) for y in range(2))
EXTRA = tuple(4*x+y for x in range(4) for y in (2, 3))
PAIRS = []
for p in (0, 1):
    pairs = []
    for r in range(4):
        if r == 3:
            pairs += [(4*((p+2*k)%4)+y, 4*((p+2*k+1)%4)+y, r) for y in range(4) for k in range(2)]
        else:
            pairs += [(4*x+(p+2*k)%4, 4*x+(p+2*k+1)%4, r) for x in range(4) for k in range(2)]
    PAIRS.append(tuple(pairs))


def step(field, p):
    out = [list(cell) for cell in field]
    for a, b, r in PAIRS[p]:
        out[a][r], out[b][r], _ = c.pair(field[a][r], field[b][r])
    return tuple(c.collision(tuple(cell))[0] for cell in out), 1-p


def prepare(d, k, modes, values):
    field = c.blank(4, 4)
    for x in range(4):
        for y in range(2):
            field[4*x+y][0:2] = [d, c.neg(d)]
            field[4*x+y][2] = c.scale((-2, 0, 2, 0)[x], c.ONE)
    field[0][3] = c.scale(2, c.power(c.RHO, k))
    field[8][3] = c.neg(field[0][3])
    for x, mode, value in zip((0, 2), modes, values):
        field[4*x+2][2] = value
        field[4*x+3][2] = c.scale(mode, value)
    return c.freeze(field)


def direction(family, k, p):
    rows = {'1':(1,-1,1,-1,1), 'J2':(-1,1,1,1,-1), 'I2':(1,1,-1,1,1)}
    return rows[family][k] * (1 if p == 0 else -1)


def run_candidate(modes, values, horizon, stop_early):
    common = None
    endpoints = {}
    ticks = 0
    changed = False
    for family, d in FAMILIES:
        for k, p0 in itertools.product(range(5), (0, 1)):
            initial = prepare(d, k, modes, values)
            source = tuple(initial[i] for i in SRC)
            extra0 = tuple(initial[i] for i in EXTRA)
            field, p = initial, p0
            ready = {}
            for t in range(1, horizon+1):
                field, p = step(field, p)
                ticks += 1
                if p == p0 and tuple(field[i] for i in SRC) == source:
                    extra = tuple(field[i] for i in EXTRA)
                    ready[t] = extra
                    changed |= extra != extra0
                    assert c.account(field) == c.account(initial)
                if field == initial and p == p0:
                    period = t
                    for t2 in range(t+1, horizon+1):
                        if t2 % period == 0:
                            ready[t2] = extra0
                        elif t2 % period in ready:
                            ready[t2] = ready[t2 % period]
                    break
            common = set(ready) if common is None else common & set(ready)
            endpoints[(family,k,p0)] = ready
            if not common and stop_early:
                return {'common':[], 'ticks':ticks, 'changed':changed, 'tested_inputs':len(endpoints)}
    witnesses = []
    for t in sorted(common):
        by_sign = {1:set(),-1:set()}
        for (family,k,p), data in endpoints.items():
            by_sign[direction(family,k,p)].add(data[t])
        clean = len(by_sign[1]) == len(by_sign[-1]) == 1 and by_sign[1] != by_sign[-1]
        disjoint = by_sign[1].isdisjoint(by_sign[-1])
        if disjoint:
            witnesses.append({'ticks':t,'distinct_records':[len(by_sign[1]),len(by_sign[-1])], 'two_clean_records':clean, 'positive':sorted(by_sign[1]), 'negative':sorted(by_sign[-1])})
    return {'common':sorted(common), 'ticks':ticks, 'changed':changed, 'tested_inputs':len(endpoints), 'witnesses':witnesses}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--horizon',type=int,default=420)
    parser.add_argument('--alphabet',choices=('roots','units','all'),default='roots')
    parser.add_argument('--no-early-stop',action='store_true')
    args = parser.parse_args()
    bases = [('one',c.ONE)]
    if args.alphabet in ('units','all'):
        bases += [('J',c.J),('I',c.INVJ)]
    if args.alphabet == 'all':
        bases += [('delta',c.sub(c.ONE,c.RHO)),('three',c.scale(3,c.ONE))]
    variants = [(name,m,mode,c.mul(base,ROOTS[m])) for name,base in bases for m in range(5) for mode in (-1,1)]
    output = {'status':'NON-CANONICAL bounded search','horizon':args.horizon,'alphabet':args.alphabet,'candidate_count':len(variants)**2,'tested_ticks':0,'interesting':[],'clean_witnesses':[]}
    complete = 0
    for i, a in enumerate(variants):
        for b in variants:
            result = run_candidate((a[2],b[2]),(a[3],b[3]),args.horizon,not args.no_early_stop)
            output['tested_ticks'] += result['ticks']
            if result.get('witnesses') or result['changed']:
                output['interesting'].append({'a':a,'b':b,**result})
            for w in result.get('witnesses',[]):
                if w['two_clean_records']:
                    output['clean_witnesses'].append({'a':a,'b':b,**w})
            complete += 1
        print(json.dumps({'progress':complete,'total':len(variants)**2,'clean':len(output['clean_witnesses']),'interesting':len(output['interesting']),'ticks':output['tested_ticks']}),flush=True)
    Path(__file__).with_name('vertical-search-'+args.alphabet+'.json').write_text(json.dumps(output,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:v for k,v in output.items() if k != 'interesting'}))


if __name__ == '__main__':
    main()
