"""Analyze complete prospective cubic chains using their original measurement blocks."""
import argparse
import csv
import math
from pathlib import Path
from statistics import NormalDist
import numpy as np

LENGTHS = (4, 6, 8, 10, 12)
STARTS = ("cold", "hot", "winding01", "winding03")
PLANES = ("01", "02", "03", "12", "13", "23")
BLOCKS = 64


def load_chains(root, length, time):
    chains = []
    for start in STARTS:
        path = root / f"L{length}-T{time}-{start}.tsv"
        with path.open() as stream:
            reader = csv.DictReader(stream, delimiter="\t")
            rows = list(reader)
        if len(rows) != BLOCKS or [int(r["block"]) for r in rows] != list(range(BLOCKS)):
            raise ValueError(f"Incomplete or unordered chain: {path.name}")
        chains.append({key: [float(r[key]) for r in rows] for key in rows[0]})
    return {key: np.array([c[key] for c in chains]) for key in chains[0]}


def rank_normal(x):
    flat = x.ravel()
    _, inv, counts = np.unique(flat, return_inverse=True, return_counts=True)
    mid = np.cumsum(counts) - (counts - 1) / 2
    quantiles = (mid - 0.375) / (flat.size + 0.25)
    normal = np.array([NormalDist().inv_cdf(q) for q in quantiles])
    return normal[inv].reshape(x.shape)


def rhat(x):
    half = x.shape[1] // 2
    parts = x.reshape(-1, half)
    def ratio(y):
        w = y.var(axis=1, ddof=1).mean()
        b = y.mean(axis=1).var(ddof=1)
        if w == 0:
            return math.inf
        return math.sqrt((half - 1) / half + b / w)
    return max(ratio(rank_normal(parts)), ratio(rank_normal(abs(parts - np.median(parts)))))


def error(x):
    n, b = x.shape
    # Whole-start heterogeneity and within-start block coarsening use equal start weights.
    estimates = [x.mean(axis=1).std(ddof=1) / math.sqrt(n)] if n > 1 else [0.]
    for k in (1, 2, 4, 8, 16):
        groups = x.reshape(n, b // k, k).mean(axis=2)
        estimates.append(math.sqrt(groups.var(axis=1, ddof=1).sum() / (b // k)) / n)
    return max(estimates)


def h(time, energy):
    n = time - 3
    if energy == 0:
        return (n - 2) / n
    return math.exp(-energy) * math.expm1(-(n - 2)*energy) / math.expm1(-n*energy)


def edge(time, ratio):
    if not 0 < ratio <= h(time, 0):
        return math.nan
    lo, hi = 0., 100.
    for _ in range(70):
        mid = (lo + hi) / 2
        if h(time, mid) > ratio:
            lo = mid
        else:
            hi = mid
    return hi


def source_moments(c, vector):
    a, b = vector
    return [a*a*c[f"C{j}"] + 2*a*b*c[f"X{j}"] + b*b*c[f"B{j}"] for j in range(4)]


def bound(c, length, time, vector=(1., 0.)):
    m0, m1, m2, m3 = source_moments(c, vector)
    d1, d2 = m1 - m2, m2 - m3
    d1_hi = d1.mean() + 3 * error(d1)
    ratio = d2.mean() / d1.mean() if d1.mean() > 0 else math.nan
    low = (d2.mean() - 3 * error(d2)) / d1_hi if d1_hi > 0 and d1.mean() > 3*error(d1) else math.nan
    limits = []
    for speed in (1.5, 2.):
        cut = 2 * math.asinh(speed * math.sin(math.pi / length))
        hc = h(time, cut)
        difference = d2 - hc*d1
        scale = (h(time, 0) - hc) / 4
        denom = m0.mean() + 3 * error(m0)
        limits.append(max(0., (difference.mean() - 3 * error(difference)) / (denom * scale)))
    return edge(time, ratio), edge(time, low), *limits


def trial_vector(c, training):
    mats = []
    for i in (1, 2):
        a, b, g = [(c[f"{s}{i}"] - c[f"{s}{i+1}"])[training].mean() for s in ("C", "X", "B")]
        mats.append(np.array([[a, b], [b, g]]))
    eig, vec = np.linalg.eigh(mats[0])
    if eig[0] <= 1e-4*eig[-1] or eig[-1] <= 0:
        return None
    inv = vec @ np.diag(eig**-0.5)
    _, basis = np.linalg.eigh(inv.T @ mats[1] @ inv)
    v = inv @ basis[:, -1]
    return v / np.linalg.norm(v)


def results(root):
    for length in LENGTHS:
        for time in (2*length, 4*length):
            c = load_chains(root, length, time)
            keys = ["plaquette", *(f"poly{i}" for i in range(4)),
                    *(k+p for k in ("wind", "flux", "global") for p in PLANES),
                    *(f"{s}{i}" for s in ("C", "X", "B") for i in range(4))]
            rh = {k: rhat(c[k]) for k in keys}
            failures = [k for k in keys if rh[k] > 1.10]
            moves = np.array([c["moves"+p].sum(axis=1) for p in PLANES], dtype=int)
            mobility = int(moves.min())
            if mobility < 8:
                failures.append("plane-mobility")
            native = bound(c, length, time)
            held = []
            for training, test in (([0, 2], [1, 3]), ([1, 3], [0, 2])):
                v = trial_vector(c, training)
                estimate = math.nan if v is None else bound({k:x[test] for k,x in c.items()}, length, time, v)[1]
                held.append(estimate)
            single = [bound({k:x[[i]] for k,x in c.items()}, length, time)[0] for i in range(len(STARTS))]
            yield (length, time, "STOP_MIXING" if failures else "PASS", max(rh.values()), mobility,
                   *native, *held, *single, ",".join(failures) or "-")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("root", type=Path)
    out = csv.writer(__import__("sys").stdout, delimiter="\t", lineterminator="\n")
    out.writerow("L T gate max_Rhat min_changes E_bound_central E_bound_adverse fraction_v1.5 fraction_v2 held_A_adverse held_B_adverse cold_edge hot_edge winding01_edge winding03_edge failures".split())
    for row in results(ap.parse_args().root):
        out.writerow(f"{x:.9g}" if isinstance(x, float) else x for x in row)
