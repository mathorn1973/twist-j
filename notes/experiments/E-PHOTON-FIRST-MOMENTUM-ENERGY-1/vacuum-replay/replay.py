"""Reproduce historical first- and second-momentum sine results and original split diagnostics."""
import argparse
import ast
import csv
import hashlib
import json
import math
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean, stdev, variance

BASE=Path(__file__).resolve().parent

def tab(path):
    with path.open() as f:
        return list(csv.DictReader(f,delimiter='\t'))

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def validate_manifest():
    originals={}
    for r in tab(BASE/'sources.tsv'):
        name=r['original_file'];old=r['original_sha256']
        if originals.setdefault(name,old)!=old or sha(BASE/r['projection'])!=r['projection_sha256']:
            raise ValueError('Source or projected digest mismatch: '+name)
    return originals

def measurements(t):
    data=[tab(BASE/'blocks'/f'T{t}-chain{i}.tsv') for i in range(8)]
    if any([int(x['block']) for x in run]!=list(range(96)) for run in data):
        raise ValueError('Incomplete lag input')
    return {(m,d):[[float(x[f'q{m}_lag{d}'])/float(x['divisor']) for x in run] for run in data]
            for m in (1,2) for d in range(5)}

def estimate(runs):
    # Preserve the original chain/block coarsening and the order of moments.
    averages=[mean(x) for x in runs]; se=[]
    for x in runs:
        errs=[]
        for k in (1,2,4,8):
            n=len(x)//k*k
            errs.append(stdev(mean(x[j:j+k]) for j in range(0,n,k))/math.sqrt(n//k))
        se.append(max(errs))
    return [mean(averages),max(stdev(averages)/math.sqrt(len(runs)),math.sqrt(sum(x*x for x in se))/len(runs))]

def report_values(name):
    line=(BASE/'reports'/name).read_text().splitlines()[0]
    return ast.literal_eval(line.split('conservative SE',1)[1].strip())

def almost(x,y):
    if not math.isclose(x,y,rel_tol=3e-13,abs_tol=5e-16):
        raise ValueError(f'Measurement mismatch: {x:.17g} {y:.17g}')

def check_gates(t):
    summary=defaultdict(list);moves=[]
    for i in range(8):
        for r in tab(BASE/'gate_stats'/f'T{t}-chain{i}.tsv'):
            if r['total_changes'] != '-':
                moves.append(int(r['total_changes']));continue
            for h in (1,2):
                summary[r['stream'],r['diagnostic']].append((float(r[f'mean_half{h}']),float(r[f'variance_half{h}'])))
    if len(moves)!=8*24:
        raise ValueError('Missing physical movement counter')
    maxima={}
    for (stream,name),pairs in summary.items():
        if len(pairs)!=16:
            raise ValueError('Missing chain half')
        within=mean(v for _,v in pairs);across=variance(m for m,_ in pairs)
        rank=math.sqrt(47/48+across/within) if within else (1. if 48*across<1e-20 else math.inf)
        family=('sidecar' if stream=='sidecar' else ('physical_obs' if name.startswith('m') else 'physical_plane'))
        maxima[family]=max(maxima.get(family,0),rank)
    original=BASE/'reports'/('direct-36-report.txt' if t==36 else 'wind-72-report.txt')
    diagnostic=original.read_text().splitlines()[-2]
    count,tail=diagnostic.split(' maximum split Rhat for planes ')
    real=int(float(count.removeprefix('min real plane changes ')))
    planes,measured=tail.split(' magnetic ')
    if real!=min(moves):
        raise ValueError('Incomplete plane mobility')
    almost(maxima['physical_plane'],ast.literal_eval(planes)[0])
    almost(maxima['physical_obs'],ast.literal_eval(measured)[0])
    if t==72:
        line=(BASE/'reports/wind-72-sidecar.txt').read_text().splitlines()[-2]
        almost(maxima['sidecar'],float(line.split()[-1]))
    if min(moves)<8 or max(maxima.values())>1.10:
        raise ValueError('Historical diagnostic threshold failed')
    return dict(minimum_changes=min(moves),**maxima)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inputs',type=Path,default=BASE.parent/'retrospective/vacuum_inputs.json')
    ap.add_argument('--admitted',type=Path,default=BASE.parent/'multiplicity/admitted-vacuum.json')
    args=ap.parse_args()
    orig=validate_manifest();inputs=json.loads(args.inputs.read_text());hist=json.loads(args.admitted.read_text())
    if sha(args.admitted)!=inputs['source_sha256']['vacuum_moment_report']:
        raise ValueError('Vacuum report digest')
    for label,file in [('T36_lag_report','direct-36-report.txt'),('T72_winding_report','wind-72-report.txt'),
                       ('T72_lag_report','wind-72-sidecar.txt'),('independent_purity_recovery','qualified-recovery.json')]:
        if orig[file]!=inputs['source_sha256'][label]:
            raise ValueError('Historical gate digest')
    recovered=json.loads((BASE/'reports/qualified-recovery.json').read_text())
    if not (recovered['accepted'] and recovered['comparator']['passed'] and recovered['independent']['passed']):
        raise ValueError('Purity gate failed')
    almost(recovered['conditional_stress_lower'],inputs['neutral_purity_lower'])
    series={t:measurements(t) for t in (36,72)}
    stats={};gates={}
    for t in (36,72):
        report=report_values('direct-36-report.txt' if t==36 else 'wind-72-sidecar.txt')
        for key,runs in series[t].items():
            mode,d=key
            estimates=estimate(runs)
            for u,v in zip(estimates,report[16*(mode-1)+3+d]):
                almost(u,v)
            if mode==1:
                for u,v in zip(estimates,inputs[f'lag_pairs_T{t}'][d]):almost(u,v)
            stats[t,mode,d]=estimates
        gates[t]=check_gates(t)
    totals={}
    for m in (1,2):
        y=(math.sqrt(1+math.sin(math.pi*m/6)**2)-math.sin(math.pi*m/6))**2
        p=estimate([[x3-2*y*x2+y*y*x1 for x1,x2,x3 in zip(a,b,c)]
                    for a,b,c in zip(*(series[72][m,j] for j in (1,2,3)))])
        target=next(r for r in hist['true_magnetic_vacuum_T36_T72']['rows'] if r['sensor']=='sin' and r['mode']==m)
        for u,v in zip(p,target['polynomial']):almost(u,v)
        if m==1:
            for u,v in zip(p,inputs['quadratic_polynomial_T72']):almost(u,v)
        u0=stats[72,m,0][0]+3*stats[72,m,0][1]
        gamma=inputs['excited_comparison_factor'];gap=inputs['neutral_gap_lower']
        l=[];u=[]
        for j in range(5):
            x,e=stats[72,m,j];h,f=stats[36,m,j]
            l.append(x-3*e-gamma*(h+3*f)-math.exp(-(72-j)*gap)*u0);u.append(x+3*e)
        bounds=[l[2]/u[1],min(1,u[2]/l[1])]
        for a,b in zip(bounds,target['mean_r']):almost(a,b)
        totals[m]=dict(tilted_mean=bounds,polynomial=p,variance_bound=(p[0]+3*p[1])/l[1],
                       visible_edge_upper=-.5*math.log(l[3]/u[1]))
    print(json.dumps({'count_per_T':8*96,'gates':gates,'sine_vacuum':totals},indent=2,sort_keys=True))

if __name__=='__main__':main()
