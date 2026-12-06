"""Replay the published historical columns and the qualified six-cube lag summaries."""
import csv
import hashlib
import json
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path


BASE = Path(__file__).resolve().parent
SIZES = (6, 8, 12, 16, 20, 24)
COLUMNS = ('sin_T_S0', 'sin_T_S1', 'sin_T_Cmid')


def kernels(size, speed):
    squared = speed * speed
    sine = math.sin(math.pi / size)
    product = math.prod(1 + squared * (sine / math.sin(math.pi * j / size))**2
                        for j in range(1, size // 2 + 1))
    return squared / (1 + squared), 1 / product


def witness(size, cutoff):
    f_cut, h_cut = kernels(size, cutoff)
    alpha = (1 - h_cut) / f_cut
    parts = 2048
    previous_f = 0.0
    ceiling = 0.0
    for j in range(1, parts + 1):
        f_right, h_right = kernels(size, cutoff * j / parts)
        ceiling = max(ceiling, 1 - h_right - alpha * previous_f)
        previous_f = f_right
    return alpha, ceiling + 1e-12


def standard_error(streams):
    count = len(streams)
    across_chains = statistics.stdev(map(statistics.mean, streams)) / math.sqrt(count)
    errors = [across_chains]
    for width in (1, 2, 4, 8, 16):
        chain_errors = []
        for stream in streams:
            blocks = [statistics.mean(stream[i:i + width]) for i in range(0, len(stream), width)]
            chain_errors.append(statistics.stdev(blocks) / math.sqrt(len(blocks)))
        errors.append(math.sqrt(sum(err**2 for err in chain_errors)) / count)
    return max(errors)


def load_blocks():
    with (BASE / 'selected_blocks.tsv').open() as handle:
        reader = csv.DictReader(handle, delimiter='\t')
        streams = defaultdict(list)
        for row in reader:
            size, index, block = (int(row[k]) for k in ('L', 'chain', 'block'))
            chain = streams[size, index]
            if block != len(chain) or row['start'] != ('cold', 'hot', 'hot', 'cold')[index]:
                raise ValueError('Unexpected start or block order.')
            chain.append(tuple(float(row[k]) for k in COLUMNS))
    if set(streams) != {(s, i) for s in SIZES for i in range(4)}:
        raise ValueError('Missing or unexpected chains.')
    if any(len(chain) != 128 for chain in streams.values()):
        raise ValueError('Every input chain must contain exactly 128 blocks.')
    return streams


def torus_rows(streams):
    for size in SIZES:
        chains = [streams[size, i] for i in range(4)]
        for cutoff in (1.5, 2.0):
            alpha, ceiling = witness(size, cutoff)
            terms = [[s0 - size * cmid - alpha * s1 for s0, s1, cmid in chain] for chain in chains]
            static = [[s0 for s0, _, _ in chain] for chain in chains]
            numerator = statistics.mean(map(statistics.mean, terms))
            denominator = statistics.mean(map(statistics.mean, static))
            lower = max(0, numerator - 3 * standard_error(terms))
            upper = denominator + 3 * standard_error(static)
            energy = 2 * math.asinh(cutoff * math.sin(math.pi / size))
            each = [statistics.mean(n) / (ceiling * statistics.mean(d)) for n, d in zip(terms, static)]
            yield ['historical_trace', size, 'static_weight', cutoff, 0, energy,
                   lower / (ceiling * upper), numerator / (ceiling * denominator), min(each), max(each)]


def vacuum_rows(inputs):
    if (not inputs['calibrated_purity'] or
        inputs['report_gate_summaries'] != {'T36': 'all direct prospective diagnostics passed',
                                           'T72_winding': 'all direct prospective diagnostics passed',
                                           'T72_magnetic': 'sidecar magnetic Rhat passed'}):
        raise ValueError('Input qualification failed.')
    gap = inputs['neutral_gap_lower']
    gamma = inputs['excited_comparison_factor']
    short, long = inputs['lag_pairs_T36'], inputs['lag_pairs_T72']
    upper = [m + 3 * e for m, e in long]
    lower = [m - 3 * e - gamma * (h + 3 * t) - math.exp(-(72 - j) * gap) * upper[0]
             for j, ((m, e), (h, t)) in enumerate(zip(long, short))]
    first = lower[1] / upper[0]
    mean_lo = lower[2] / upper[1]
    mean_hi = upper[2] / lower[1]
    av, err = inputs['quadratic_polynomial_T72']
    variance_bound = (av + 3 * err) / lower[1]
    yield ['qualified_vacuum', 6, 'visible_edge', None, gap, -0.5 * math.log(lower[3]/upper[1]),
           None, None, None, None]
    for cutoff in (1.5, 2.0):
        energy = 2 * math.asinh(cutoff * math.sin(math.pi / 6))
        rcut = math.exp(-energy)
        delta = max(0, mean_lo - rcut)
        probability = delta**2 / (delta**2 + variance_bound)
        weight = first * max(probability, probability**2 / mean_hi)
        yield ['qualified_vacuum', 6, 'equal_time_weight', cutoff, 0, energy, weight, None, None, None]
    start = math.exp(-gap)
    for energy in (0.98, 0.99, 1.0):
        threshold = math.exp(-energy)
        numerator = lower[3] - threshold**2 * upper[1]
        denominator = upper[0] * start * (start**2 - threshold**2)
        yield ['qualified_vacuum', 6, 'equal_time_weight', None, 0, energy,
               max(0, numerator / denominator), None, None, None]


def main():
    inputs = json.loads((BASE / 'vacuum_inputs.json').read_text())
    digest = hashlib.sha256((BASE / 'selected_blocks.tsv').read_bytes()).hexdigest()
    if digest != inputs['selected_blocks_sha256']:
        raise ValueError('Selected-block digest mismatch.')
    writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    writer.writerow(('evidence', 'L', 'quantity', 'speed_cut', 'E_lo', 'E_hi', 'adverse_fraction',
                     'central_fraction', 'lowest_chain_central', 'highest_chain_central'))
    for row in (*torus_rows(load_blocks()), *vacuum_rows(inputs)):
        writer.writerow(['NA' if v is None else format(v, '.10f') if isinstance(v, float) else v for v in row])


if __name__ == '__main__':
    main()
