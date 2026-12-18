"""Reconstruct coherent-flux windows from complete recorded configurations."""
import argparse
import gzip
import hashlib
import json
import math
import os
import resource
from pathlib import Path
import sys

for name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[name] = '1'
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from analyze import PLANES, STARTS, bound, error, load_chains, rhat

SP = (0, 1, 3)
TM = (2, 4, 5)
MOMENTS = [f'C{j}' for j in range(5)]


def memory_guard():
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if rss*(1 if sys.platform == "darwin" else 1024) > 3*1024**3:
        os._exit(137)


def quantized_log(q, center, stiffness):
    value = -np.minimum(stiffness * (np.minimum(q, 2.) - center)**2, 900.)
    whole = np.floor(value)
    return whole*np.log(2.) + np.log(np.floor(1024*np.exp2(value-whole)+.5)/1024.)


def bennett(difference, left, right):
    """Bennett's equal-count equation on occupied integer flux pairs."""
    active = left + right > 0
    d, l, r = difference[active], left[active], right[active]
    if l.sum() != r.sum() or not l.sum():
        raise ValueError('Bennett edge requires two nonempty equal sample counts')
    lo, hi = d.min()-30., d.max()+30.
    for _ in range(54):
        mid = (lo+hi)/2
        sigmoid = 1/(1+np.exp(np.clip(mid-d, -700, 700)))
        complement = 1/(1+np.exp(np.clip(d-mid, -700, 700)))
        if l@sigmoid > r@complement:
            lo = mid
        else:
            hi = mid
    return float(mid), float(l@sigmoid/l.sum())


def mixture(indices, logbias, parents):
    """Relative partition functions and unnormalized inverse mixture weights."""
    _, _, nr = indices.shape
    hist = np.stack([np.bincount(indices[:, :, j].ravel(), minlength=len(logbias))
                     for j in range(nr)])
    logz, overlaps = np.zeros(nr), []
    for j, parent in enumerate(parents[1:], 1):
        delta, overlap = bennett(logbias[:, j]-logbias[:, parent], hist[parent], hist[j])
        logz[j] = logz[parent]+delta
        overlaps.append(overlap)
    potentials = logbias-logz
    peak = potentials.max(axis=1)
    logw = -peak-np.log(np.exp(potentials-peak[:, None]).sum(axis=1))
    # The arbitrary common Z cancels in every normalized observable.
    w = np.exp(logw-logw[indices].max())[indices]
    if np.any(w <= 0) or not np.isfinite(w).all():
        raise ValueError('Nonpositive or nonfinite importance weights')
    return w, logz, overlaps, hist


def trips(g, align, walkers, nr_total):
    """A visit concerns one material field, including gaps spent in excluded rungs."""
    visits, coverage, anchors = [], [], []
    for family in (SP, TM):
        part = g[..., list(family)].reshape(*walkers.shape, 3)
        aligned = align[..., list(family)].reshape(*walkers.shape, 3)
        magnitude = np.abs(part)
        largest = magnitude.max(axis=-1)
        high = (magnitude >= .75) & (aligned >= .60) & (magnitude == largest[..., None])
        low = largest <= .25
        coverage.append([[bool((high[..., j] & (part[..., j]*sign > 0)).any())
                          for sign in (1, -1)] for j in range(3)])
        stage = np.zeros(nr_total, dtype=np.int8)
        anchored = np.zeros_like(stage)
        count = returned = 0
        for pos, identities in enumerate(walkers):
            l, h = identities[low[pos]], identities[high[pos].any(axis=1)]
            count += np.count_nonzero(stage[l] == 2)
            stage[l] = 1
            stage[h[stage[h] == 1]] = 2
            if low[pos, 0]:
                w = identities[0]
                returned += int(anchored[w] == 2)
                anchored[w] = 1
            anchored[h[anchored[h] == 1]] = 2
        visits.append(int(count))
        anchors.append(returned)
    return visits, coverage, anchors


def encode_hist(pairs, hist, rungs):
    # Each row records the integer magnetic numerator, temporal numerator, and
    # its occupancy in each retained rung, allowing independent BAR reanalysis.
    present = hist.sum(axis=0) > 0
    return {'rungs': list(rungs), 'rows': np.column_stack((pairs[present], hist[:, present].T)).tolist()}


def analyze_chain(path, t, *, long=False, scheme='all', histfile=None):
    with gzip.open(path, 'rt') as fh:
        fields = fh.readline().strip().split('\t')
        raw = np.loadtxt(fh, ndmin=2)
    blocks, batch, count = 64, 128 if long else 64, 20
    nr = 1+count*(1 if t == 8 else 2)
    memory_guard()
    if raw.shape != (blocks*batch*nr, len(fields)) or not np.isfinite(raw).all():
        raise ValueError('Incomplete or nonfinite data')
    x = raw.reshape(blocks, batch, nr, -1)
    col = lambda key: x[..., fields.index(key)]
    if not (np.all(col('block') == np.arange(blocks)[:, None, None]) and
            np.all(col('sample') == np.arange(batch)[None, :, None]) and
            np.all(col('rung') == np.arange(nr)[None, None, :])):
        raise ValueError('Unexpected row ordering')
    identities = col('walker').astype(int)
    if not np.all(np.sort(identities, axis=2) == np.arange(nr)):
        raise ValueError('Walker identities are not a permutation')
    if scheme == 'all':
        first, stop = 0, nr
    elif (scheme == 'biased' and t == 8) or (scheme == 'magnetic' and t != 8):
        first, stop = 1, count+1
    elif scheme == 'temporal' and t != 8:
        first, stop = count+1, nr
    else:
        raise ValueError('Invalid window bank for this time')
    bank = slice(first, stop)
    plane_counts = [64 if p.endswith('3') else 8*t for p in PLANES]
    rawg = np.stack([col('g'+p)[..., bank] for p in PLANES], axis=-1)
    g = rawg/plane_counts
    aligned = np.stack([col('align'+p)[..., bank] for p in PLANES], axis=-1)
    retained = range(first, stop)
    visits, covered, anchored = trips(g, aligned, identities[..., bank].reshape(-1, len(retained)), nr)
    # For a restricted bank the edge from a removed parent is excluded.
    child_rungs = list(retained)[1:]
    swaps = col('swap')[:, -1, child_rungs].sum(axis=0)
    attempts = col('tries')[:, -1, child_rungs].sum(axis=0)
    if (attempts <= 0).any() or (swaps > attempts).any():
        raise ValueError('Invalid exchanges')
    q = [np.abs(rawg[..., list(ids)]).max(axis=-1).astype(int) for ids in (SP, TM)]
    pairs, indices = np.unique(np.stack([v.ravel() for v in q], axis=1), axis=0, return_inverse=True)
    indices = indices.reshape(q[0].shape)
    logbias = np.zeros((len(pairs), len(retained)))
    parents = []
    for j, rung in enumerate(retained):
        level = (rung-1)%count+1
        parents.append(0 if rung == 0 or level == 1 else j-1)
        if rung:
            which = np.maximum(pairs[:, 0], pairs[:, 1])/64 if t == 8 else (
                pairs[:, 0]/(8*t) if rung <= count else pairs[:, 1]/64)
            logbias[:, j] = quantized_log(which, level/18, 640)
    w, logz, overlaps, hist = mixture(indices, logbias, parents)
    memory_guard()
    if histfile:
        with histfile.open('wb') as stream, gzip.GzipFile(filename='', fileobj=stream, mode='wb', mtime=0) as gz:
            gz.write(json.dumps(encode_hist(pairs, hist, retained), separators=(',', ':')).encode())
    classes = (q[0]/(8*t), q[1]/64)
    bw = w.sum(axis=(1, 2))
    direct, strat = {}, {}
    def record(key, v, native):
        direct[key] = native.mean(axis=1).tolist()
        summed = (w*v).sum(axis=(1, 2))
        mean = summed.sum()/bw.sum()
        strat[key] = (mean + (summed-mean*bw)/bw.mean()).tolist()
    for key, source in [('plaquette', 'plaq'), *[(f'poly{i}', f'poly{i}') for i in range(4)],
                        *[(f'{s}{j}', f'{s}{j}') for s in 'CXB' for j in range(5)]]:
        v = col(source)
        record(key, v[..., bank], v[..., 0])
    native_norm2 = np.zeros((blocks, batch))
    native_min_moves = 10**9
    for i, p in enumerate(PLANES):
        for key, source in [('wind', 'w'), ('flux', 'f')]:
            v = col(source+p)
            record(key+p, v[..., bank], v[..., 0])
        native = col('g'+p)[..., 0]/plane_counts[i]
        record('global'+p, g[..., i], native)
        record('global_sq'+p, g[..., i]**2, native**2)
        native_norm2 += native**2
        native_min_moves = min(native_min_moves, int(np.count_nonzero(np.diff(col('f'+p)[..., 0].ravel()))))
    record('global_norm2', (g*g).sum(axis=-1), native_norm2)
    sequence = lambda qq, ww: [float(ww[v >= .75].sum()/ww.sum()) for v in qq]
    tail = sequence(classes, w)
    tail_ess = []
    for v in classes:
        a = w[v >= .75]
        tail_ess.append(float(a.sum()**2/(a@a)) if a.size else 0.)
    sensitivity = []
    independent = []
    if long:
        for parts in (2, 8):
            group_values = []
            for sl in np.array_split(np.arange(blocks), parts):
                memory_guard()
                ww, _, _, _ = mixture(indices[sl], logbias, parents)
                group_values.append({key: float((ww*col(key)[sl, :, bank]).sum()/ww.sum())
                                     for key in MOMENTS})
                if parts == 2:
                    sensitivity.append(sequence([v[sl] for v in classes], ww))
            if parts == 8:
                independent = group_values
    mask = classes[0] > .25
    return dict(time=t, long=long, scheme=scheme, rate_min=float(np.min(swaps/attempts)),
                accept_min=int(swaps.min()), overlap_min=min(overlaps), trips=visits,
                anchored=anchored, signed=covered, fixed_moves_min=native_min_moves, tail=tail,
                low=[float(w[v <= .25].sum()/w.sum()) for v in classes], half_tails=sensitivity,
                tail_ess=tail_ess, independent_groups=independent,
                complement_C0=float((w*col('C0')[..., bank]*mask).sum()/w.sum()),
                ess=float(w.sum()**2/(w.size*np.sum(w*w))), logZ=logz.tolist(),
                direct=direct, stratified=strat)


def assess(rows, t, heldout=None):
    failures = []
    long, scheme = rows[0]['long'], rows[0]['scheme']
    if any((s['time'], s['long'], s['scheme']) != (t, long, scheme) for s in rows):
        raise ValueError('Inconsistent stream provenance')
    native = {k: np.array([s['direct'][k] for s in rows]) for k in rows[0]['direct']}
    strat = {k: np.array([s['stratified'][k] for s in rows]) for k in native}
    inputs = native if scheme == 'all' else strat
    rh = {k: float(rhat(v)) for k, v in inputs.items()}
    for i, r in enumerate(rows):
        checks = {'exchange': r['rate_min'] >= .05 and r['accept_min'] >= 16,
                  'walker-crossings': min(r['trips']) >= 4,
                  'dominant-magnetic': sum(any(x) for x in r['signed'][0]) >= 2,
                  'importance-ESS': r['ess'] >= .02}
        if scheme == 'all':
            checks['fixed-plane'] = r['fixed_moves_min'] >= 8
        else:
            checks['bennett-overlap'] = r['overlap_min'] >= .10
        if long:
            checks['anchored'] = min(r['anchored']) >= 1
            checks['tail-ESS'] = min(r['tail_ess']) >= 100
            checks['half-stability'] = all(v/4 <= half[j] <= 4*v and v > 0
                                           for half in r['half_tails'] for j, v in enumerate(r['tail']))
        failures.extend(f'{i}/{k}' for k,v in checks.items() if not v)
    for j in range(3):
        for a in range(2):
            if not any(r['signed'][0][j][a] for r in rows):
                failures.append(f'magnetic-sign-{j}-{a}')
    tails = np.array([s['tail'][0] for s in rows])
    spread = math.exp(np.abs(np.log(tails)-np.log(tails).mean()).max()) if np.all(tails > 0) else math.inf
    if spread > 3:
        failures.append('sector-probability-spread')
    lagcheck = {}
    for k in MOMENTS:
        if scheme == 'all':
            diff = native[k]-strat[k]
            delta, se = diff.mean(), error(diff)
        else:
            if heldout is None:
                failures.append('missing-independent-native-reference')
                break
            groups = np.array([[v[k] for v in r['independent_groups']] for r in rows])
            group_se = math.sqrt(groups.var(axis=1, ddof=1).sum()/groups.shape[1])/len(rows)
            delta = strat[k].mean()-heldout[k].mean()
            se = math.hypot(max(group_se, error(strat[k])), error(heldout[k]))
        lagcheck[k] = [float(delta), float(se)]
        if abs(delta) > .0005+4*se:
            failures.append('moment-'+k)
    failures += ['rhat-'+k for k, v in rh.items() if not v <= 1.10]
    return dict(time=t, long=long, scheme=scheme, gate='STOP_MIXING' if failures else 'PASS',
                failures=failures, worst_rhat=max(rh, key=rh.get), max_rhat=max(rh.values()),
                rhat=rh, spatial_high=tails.tolist(), max_factor=spread, native_lag_check=lagcheck,
                thermal_diagnostic_direct=list(bound(native, 8, t)),
                thermal_diagnostic_stratified=list(bound(strat, 8, t)))


def finite(obj):
    if isinstance(obj, dict):
        return {k: finite(v) for k, v in obj.items()}
    if isinstance(obj, (tuple, list)):
        return [finite(v) for v in obj]
    return None if isinstance(obj, float) and not math.isfinite(obj) else obj


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('input', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('time', type=int, choices=[8, 16, 32])
    p.add_argument('--long', action='store_true')
    p.add_argument('--scheme', choices=['all', 'biased', 'magnetic', 'temporal'], default='all')
    p.add_argument('--heldout', type=Path)
    p.add_argument('--index', type=int, choices=range(4))
    a = p.parse_args()
    if a.scheme != 'all' and not a.long:
        p.error('The separate reconstruction uses the frozen long series')
    a.output.mkdir(parents=True, exist_ok=True)
    results = []
    for i, label in enumerate(STARTS):
        tag = f'L8-T{a.time}-{label}'
        raw = a.input/(tag+'.tsv.gz')
        out = a.output/(tag+'.json')
        if raw.is_file() and (a.index is None or i == a.index):
            r = analyze_chain(raw, a.time, long=a.long, scheme=a.scheme, histfile=a.output/(tag+'-hist.json.gz'))
            digest = hashlib.sha256()
            with raw.open('rb') as stream:
                for part in iter(lambda: stream.read(1024*1024), b''):
                    digest.update(part)
            r['compressed_sha256'] = digest.hexdigest()
            out.write_text(json.dumps(finite(r), separators=(',', ':'), allow_nan=False)+'\n')
        elif out.is_file():
            r = json.loads(out.read_text())
        else:
            continue
        results.append(r)
    if len(results) == 4:
        hold = load_chains(a.heldout, 8, a.time) if a.heldout else None
        print(json.dumps(finite(assess(results, a.time, hold)), indent=2, allow_nan=False))
