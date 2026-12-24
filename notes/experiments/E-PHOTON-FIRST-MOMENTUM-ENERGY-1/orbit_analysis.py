"""Run the previous spectral estimator with additional orientation and lag mixing guards."""
import argparse
import csv
import sys
from pathlib import Path

import numpy as np
from analyze import PLANES, bound, load_chains, rhat, trial_vector
from orbit_run import TIMES


def result(root, t):
    c = load_chains(root, 4, t)
    if not all(np.all(np.isfinite(v)) for v in c.values()):
        raise ValueError('Nonfinite measurement')
    keys = ['plaquette', *(f'poly{i}' for i in range(4)),
            *(k+p for k in ('wind', 'flux', 'global', 'global_sq') for p in PLANES),
            'global_norm2', *(f'{s}{i}' for s in ('C','X','B') for i in range(5))]
    if not np.allclose(c['global_norm2'], sum(c['global_sq'+p] for p in PLANES),
                       rtol=1e-13, atol=1e-13):
        raise ValueError('Squared global flux sum mismatch')
    for p in PLANES:
        if np.any(c['global_sq'+p]+1e-12 < c['global'+p]**2) or np.any(c['wind'+p]+1e-12 < c['global_sq'+p]):
            raise ValueError('Mean-square flux Jensen mismatch')
    diagnostic = {k: rhat(c[k]) for k in keys}
    failed = [k for k,v in diagnostic.items() if not v<=1.1]
    changes = min(int(c['moves'+p].sum(axis=1).min()) for p in PLANES)
    if changes < 8:
        failed.append('plane-mobility')
    held = []
    for train, test in (([0,2],[1,3]),([1,3],[0,2])):
        v = trial_vector(c,train)
        held.append(float('nan') if v is None else bound({k:a[test] for k,a in c.items()},4,t,v)[1])
    each = [bound({k:a[[i]] for k,a in c.items()},4,t)[0] for i in range(4)]
    return [4,t,'STOP_MIXING' if failed else 'PASS',max(diagnostic,key=diagnostic.get),
            max(diagnostic.values()),changes,*bound(c,4,t),*held,*each,','.join(failed) or '-']


if __name__ == '__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('root',type=Path)
    ap.add_argument('--time',type=int,choices=TIMES)
    opts=ap.parse_args()
    out=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
    out.writerow('L T gate worst max_Rhat min_changes E_central E_adverse frac1.5 frac2 held_A held_B cold hot wound01 wound03 failures'.split())
    for t in TIMES if opts.time is None else (opts.time,):
        out.writerow(result(opts.root,t))
