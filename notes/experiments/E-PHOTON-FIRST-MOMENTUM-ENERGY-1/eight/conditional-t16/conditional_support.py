"""Count T16 conditional flux support from the four archived long-window histograms."""
import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path
import sys

STARTS = ('cold', 'hot', 'winding01', 'winding03')
BANKS = {'native': range(1), 'magnetic': range(1, 21), 'temporal': range(21, 41)}


def read_json(path):
    with gzip.open(path, 'rt') as stream:
        return json.load(stream)


def inventory(results):
    for start in STARTS:
        stem = 'L8-T16-' + start
        hist_path = results / 'long-all' / (stem + '-hist.json.gz')
        histogram = read_json(hist_path)
        if histogram['rungs'] != list(range(41)):
            raise ValueError('Expected the native rung and both full banks')
        counts = [[0] * 4 for _ in range(41)]
        for spatial, temporal, *occupancies in histogram['rows']:
            if len(occupancies) != 41 or any(n < 0 for n in occupancies):
                raise ValueError('Invalid joint flux histogram')
            quadrant = 2 * (spatial > 32) + (temporal > 16)
            for rung, number in enumerate(occupancies):
                counts[rung][quadrant] += number
        if any(sum(row) != 8192 for row in counts):
            raise ValueError('Incomplete rung')
        temporal_report = read_json(results / 'long-temporal' / (stem + '.json.gz'))
        full_report = read_json(results / 'long-all' / (stem + '.json.gz'))
        if (not temporal_report['long'] or temporal_report['time'] != 16 or
                temporal_report['scheme'] != 'temporal' or
                full_report['compressed_sha256'] != temporal_report['compressed_sha256']):
            raise ValueError('Temporal and full bank records disagree')
        positive_axes = [axis + sign for axis, exists in zip(('xy', 'xz', 'yz'), temporal_report['signed'][0])
                         for sign, seen in zip(('+', '-'), exists) if seen]
        for bank, rungs in BANKS.items():
            values = [sum(counts[j][quad] for j in rungs) for quad in range(4)]
            range_count = sum(counts[j][2] + counts[j][3] > 0 for j in rungs)
            joint_count = sum(min(counts[j][2], counts[j][3]) > 0 for j in rungs)
            yield dict(start=start, bank=bank, AB=values[0], ABc=values[1], AcB=values[2], AcBc=values[3],
                       rungs_with_Ac=range_count, rungs_with_AcB_and_AcBc=joint_count,
                       high_aligned_spatial_signs_temporal_bank=','.join(positive_axes) or 'none',
                       raw_sha256=full_report['compressed_sha256'], histogram_sha256=hashlib.sha256(hist_path.read_bytes()).hexdigest())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('results', type=Path, help='directory containing long-all and long-temporal')
    rows = list(inventory(parser.parse_args().results))
    writer = csv.DictWriter(sys.stdout, fieldnames=rows[0].keys(), delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
