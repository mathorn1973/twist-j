"""Compare the original sine on neutral eight- and six-cube transverse sectors."""
import argparse
import gzip
import json
import math
from pathlib import Path
import sys

import numpy as np
EXPERIMENT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(EXPERIMENT/'eight-filters'))
from edge_filters import Moments, power


def six_cube():
    inp = json.loads((EXPERIMENT/'retrospective/vacuum_inputs.json').read_text())
    if not inp['calibrated_purity'] or len(inp['report_gate_summaries']) != 3:
        raise ValueError('Expected the qualified six-cube inputs')
    upper = [m+3*e for m, e in inp['lag_pairs_T72']]
    lower = [m-3*e-inp['excited_comparison_factor']*(x+3*y)
             -math.exp(-(72-j)*inp['neutral_gap_lower'])*upper[0]
             for j, ((m, e), (x, y)) in enumerate(zip(inp['lag_pairs_T72'], inp['lag_pairs_T36']))]
    p, e = inp['quadratic_polynomial_T72']
    variance = (p+3*e)/lower[1]
    h = math.exp(-.88)
    d = h-upper[2]/lower[1]
    if d <= 0 or variance < 0 or min(lower) <= 0:
        raise ValueError('Six-cube tilted tail upper unavailable')
    return (upper[1]/lower[0])*variance/(h*(variance+d*d))


def endpoints(package):
    data, flags = [], []
    for i in range(8):
        with gzip.open(package/f'start-{i}-endpoint.tsv.gz','rt') as f:
            names = f.readline().split()
            indices = [names.index(key) for key in ['sewn','C0','C1','C2','C3','C4']]
            records = np.loadtxt(f, usecols=indices)
        if not np.isfinite(records).all() or not np.isin(records[:, 0], [0, 1]).all():
            raise ValueError('Bad endpoint data')
        flags.append(records[:,0].astype(bool))
        data.append(records[:,1:])
    a, b = np.stack(data), np.stack(flags)
    return Moments(a, ~b), Moments(a, b)


def compare(package):
    summary = json.loads((package/'summary.json').read_text())
    if summary['target'] != 'cube8':
        raise ValueError('Expected eight-cube physical observations')
    if not summary['qualifies']:
        return {'qualified': False, 'reason': 'native purity or sampling test failed'}
    s = 16 if summary.get('ensemble') == 'center-neutral' else 32
    short, observed = endpoints(package)
    p = summary['pooled']['lower_P']
    if not .5 < p < 1:
        raise ValueError('Invalid lower purity')
    r = (1-math.sqrt(2*p-1))/(1+math.sqrt(2*p-1))
    gamma = r*(1+r)
    lo, hi = 0., 1.
    for _ in range(64):
        m = (lo+hi)/2
        if (1+12*m*m)/(1+12*m)**2 > p:
            lo = m
        else:
            hi = m
    rmax = hi**(1/s)+1e-13
    u = [observed.bounds(power(i))[1] for i in range(5)]
    l = [max(0., observed.bounds(power(i))[0]-gamma*short.bounds(power(i))[1]) for i in range(5)]
    y = math.exp(-2*math.asinh(math.sin(math.pi/8)))
    qp = observed.bounds(power(3)-2*y*power(2)+y*y*power(1))[1]
    if min(u) <= 0 or qp < 0:
        raise ValueError('Invalid positive moment envelope')
    cuts = {}
    for label, h in [('0.459',.459),('0.45901',.45901),('E6_floor',math.exp(-.77870)),
                     ('E0.80',math.exp(-.8)),('E0.88',math.exp(-.88)),
                     ('v1.5',math.exp(-2*math.asinh(1.5*math.sin(math.pi/8))))]:
        g = power(3)-h*power(2)
        group = {}
        centers = (.38, .40, .42, .43, .44)
        if label == 'v1.5':
            centers += (h/2, .9*h)
        for center in centers:
            if center >= h:
                continue
            amp = 1 if 2*center <= h else h*h/(4*center*(h-center))
            major = amp*(power(3)-2*center*power(2)+center**2*power(1))
            high = short.bounds(major)[1]
            if high < 0:
                raise ValueError('Upper envelope for positive cubic is negative')
            num = observed.bounds(g)[0]-gamma*high
            group[f'{center:.8f}'] = max(0.,num/(u[0]*rmax**2*(rmax-h))) if rmax>h else 0.
        cantelli = 0.
        if l[1] > 0 and l[2]/u[1] > h:
            var = qp/l[1]
            d = l[2]/u[1]-h
            mass = d*d/(d*d+var)
            mean_hi = min(rmax, u[2]/l[1]+math.sqrt(var*(1-mass)/mass))
            cantelli = l[1]/u[0]*mass/mean_hi
        cuts[label] = {'h':h,'energy':-math.log(h),'filter_lower_fractions':group,
                       'cantelli_lower_fraction':cantelli,'best_lower':max(cantelli,*group.values())}
    return {'qualified':True,'base_time':s,'R_upper':r,'gamma_upper':gamma,'rmax_upper':rmax,
            'window_results':cuts}


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('package',type=Path,nargs='?')
    a = ap.parse_args()
    ans = {'L6_vacuum_mass_at_or_below_0.88_upper':six_cube()}
    if a.package:
        ans['L8'] = compare(a.package)
    print(json.dumps(ans, indent=2, allow_nan=False))
