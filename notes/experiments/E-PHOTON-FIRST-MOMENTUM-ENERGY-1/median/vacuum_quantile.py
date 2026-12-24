"""Retrospective full equal-time vacuum energy median on the four- and six-cubes."""
import argparse
import csv
import json
import math
from pathlib import Path
import sys


def calculate(experiment):
    sys.path.insert(0, str(experiment.resolve()))
    from analyze import error, load_chains

    with (experiment / 'orbit-results.tsv').open() as f:
        qualified = {int(r['T']): r['gate'] for r in csv.DictReader(f,delimiter='\t')}
    assert qualified[16] == qualified[128] == 'PASS'
    proj = json.loads((experiment / 'purity-recovery/L4-result.json').read_text())
    assert proj['target'] == 'L4' and proj['accepted'] and proj['qualifies'] and proj['physical']
    P = proj['lower_P']
    assert .5 < P < 1
    b = (1 + math.sqrt(2*P-1))/2
    gamma = ((1-b)/b)**7 / b
    data = experiment / 'orbit-blocks'
    s = load_chains(data,4,16)
    t = load_chains(data,4,128)
    def up(x):
        return float(x.mean()+3*error(x))
    def down(x):
        return float(x.mean()-3*error(x))
    norm = down(t['C0']) - gamma*up(s['C0'])
    theta = .23
    cubic = t['C3'] - 2*theta*t['C2'] + theta**2*t['C1']
    q = up(cubic)
    r = math.exp(-1.22)
    assert r > theta and norm > 0 and q >= 0
    four = q/(norm*r*(r-theta)**2)

    inp = json.loads((experiment/'retrospective/vacuum_inputs.json').read_text())
    assert inp['calibrated_purity'] and inp['report_gate_summaries'] == {
        'T36':'all direct prospective diagnostics passed','T72_winding':'all direct prospective diagnostics passed',
        'T72_magnetic':'sidecar magnetic Rhat passed'}
    upper = [m + 3*se for m,se in inp['lag_pairs_T72']]
    lower = [m-3*se-inp['excited_comparison_factor']*(x+3*y)
             -math.exp(-(72-d)*inp['neutral_gap_lower'])*upper[0]
             for d,((m,se),(x,y)) in enumerate(zip(inp['lag_pairs_T72'],inp['lag_pairs_T36']))]
    poly, se = inp['quadratic_polynomial_T72']
    assert min(lower)>0
    var_upper = (poly+3*se)/lower[1]
    mean_lower, mean_upper = lower[2]/upper[1], upper[2]/lower[1]
    delta = mean_lower - math.exp(-1.19)
    assert delta>0 and var_upper>=0
    f = delta**2/(delta**2+var_upper)
    six = lower[1]/upper[0]*max(f, f**2/mean_upper)
    def jensen_bound(r_cut):
        delta = mean_lower - r_cut
        assert delta>0
        p = delta**2/(delta**2+var_upper)
        # E[r|A] <= E[r] + sd(r)*sqrt((1-Pr(A))/Pr(A)); apply Jensen to 1/r.
        conditional_mean_upper = mean_upper + math.sqrt(var_upper*(1-p)/p)
        return lower[1]/upper[0]*p/conditional_mean_upper
    six_tight = jensen_bound(math.exp(-1.13))
    same_window = jensen_bound(0.25)
    assert four<.45338 and six>.51869 and six_tight>.52147 and same_window>.7621107
    print(f'L4 p0(128)·Cvac(0) lower = {norm:.10f}')
    print(f'L4 thermal cubic upper = {q:.12f}')
    print(f'L4 equal-time fraction at E <= 1.22 is at most {four:.10f}')
    print(f'L6 equal-time fraction at E < 1.19 is at least {six:.10f}')
    print(f'L6 equal-time fraction at E < 1.13 is at least {six_tight:.10f}')
    print(f'L6 equal-time fraction at E < log(4) is at least {same_window:.10f}')
    print('Conditional half-weight energy: E50(6) < 1.13 < 1.22 < E50(4)')


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('experiment',type=Path,help='E-PHOTON-FIRST-MOMENTUM-ENERGY-1 directory')
    calculate(ap.parse_args().experiment)
