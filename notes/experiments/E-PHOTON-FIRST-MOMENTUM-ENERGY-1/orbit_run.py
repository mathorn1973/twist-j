"""One complete chronological independent physical-orbit replica at a time."""
import argparse
import csv
import os
import subprocess
from pathlib import Path

STARTS = ('cold', 'hot', 'winding01', 'winding03')
TIMES = (16, 32, 64, 128)


def run_group(binary, root, time):
    for index, start in enumerate(STARTS):
        seed = 2602791301 + 1009 * time + 17 * index
        target = root / f'L4-T{time}-{start}.tsv'
        if target.exists():
            raise FileExistsError(target)
        pending = target.with_suffix('.part')
        with pending.open('x') as stream:
            subprocess.run([str(binary), '4', str(time), start, str(seed),
                            '4096', '64', '256', '2'], stdout=stream, check=True)
        with pending.open() as stream:
            rows = list(csv.DictReader(stream, delimiter='\t'))
        if [int(r['block']) for r in rows] != list(range(64)):
            raise ValueError(f'Incomplete block series for {target.name}')
        os.rename(pending, target)
        print(target.name, flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('binary', type=Path)
    ap.add_argument('output', type=Path)
    ap.add_argument('--time', type=int, choices=TIMES)
    args = ap.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for t in (TIMES if args.time is None else (args.time,)):
        run_group(args.binary.resolve(), args.output, t)
