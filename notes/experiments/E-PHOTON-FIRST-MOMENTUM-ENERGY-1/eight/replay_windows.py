"""Replay and cross-check energy, gates and physical tails from compact inputs."""
import argparse
import gzip
import json
import math
from pathlib import Path
import sys

import window_analysis as wa
import numpy as np


def log_bias(q, center):
    y = -min(640*(min(q, 2)-center)**2, 900.)
    lo = math.floor(y)
    return lo*math.log(2)+math.log(math.floor(1024*2**(y-lo)+.5)/1024)


def independent_tail(histogram, time):
    """Reconstruct weights from integer counts, without trajectory samples."""
    data = json.loads(gzip.decompress(histogram.read_bytes()))
    rows = np.array(data['rows'], dtype=int)
    counts = rows[:, 2:]
    rungs = data['rungs']
    if np.any(counts < 0) or min(counts.sum(axis=0)) != max(counts.sum(axis=0)):
        raise ValueError('Unexpected per-rung histogram size')
    tags = rows[:, :2]
    lb = np.zeros_like(counts, dtype=float)
    lz = np.zeros(len(rungs))
    for j, rung in enumerate(rungs):
        if rung == 0:
            continue
        lev = (rung-1)%20 + 1
        center = lev/18
        q = tags.max(axis=1)/64 if time == 8 else (
            tags[:, 0]/(8*time) if rung <= 20 else tags[:, 1]/64)
        lb[:, j] = [log_bias(v, center) for v in q]
        if j:
            parent = 0 if lev == 1 else j-1
            d = lb[:, j]-lb[:, parent]
            # Invert from the direct detailed-balance overlap equation, retaining
            # only occupied integer bins at either endpoint. Each has equal count.
            sel = (counts[:, j]+counts[:, parent]) > 0
            v = d[sel]
            left, right = counts[sel, parent], counts[sel, j]
            a, b = v.min()-40, v.max()+40
            for _ in range(65):
                mid = (a+b)/2
                gain = (left/(1+np.exp(np.clip(mid-v,-690,690)))).sum()
                loss = (right/(1+np.exp(np.clip(v-mid,-690,690)))).sum()
                if gain > loss:
                    a = mid
                else:
                    b = mid
            lz[j] = lz[parent]+(a+b)/2
    logmix = np.logaddexp.reduce(lb-lz, axis=1)
    mass = counts.sum(axis=1)*np.exp(logmix.min()-logmix)
    return [(mass[tags[:, i] >= .75*den].sum()/mass.sum()) for i, den in enumerate((8*time,64))]


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('blocks', type=Path)
    ap.add_argument('time', type=int)
    ap.add_argument('--heldout', type=Path)
    a = ap.parse_args()
    rows = []
    for name in wa.STARTS:
        tag = f'L8-T{a.time}-{name}'
        p = a.blocks/(tag+'.json.gz')
        data = json.loads(gzip.decompress(p.read_bytes()))
        tails = independent_tail(a.blocks/(tag+'-hist.json.gz'), a.time)
        if not np.allclose(tails, data['tail'], rtol=1e-8, atol=1e-14):
            raise ValueError(f'Flux-tail audit mismatch for {tag}')
        rows.append(data)
    reference = wa.load_chains(a.heldout,8,a.time) if a.heldout else None
    print(json.dumps(wa.finite(wa.assess(rows,a.time,reference)),indent=2,allow_nan=False))
