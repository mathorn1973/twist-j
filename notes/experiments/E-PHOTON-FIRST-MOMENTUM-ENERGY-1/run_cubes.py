"""Run the prospectively seeded cubic grid, serially unless a small worker cap is given."""
import argparse
import csv
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
from analyze import BLOCKS, LENGTHS, STARTS


def run(binary, root, length, time, idx):
    start = STARTS[idx]
    seed = 2026120600 + 10000 * length + 100 * time + idx
    out = root / f"L{length}-T{time}-{start}.tsv"
    if out.exists():
        raise ValueError(f"Output already exists: {out}")
    part = out.with_suffix(".part")
    with part.open("x") as stream:
        subprocess.run([binary, str(length), str(time), start, str(seed),
                        "2048", str(BLOCKS), "32", "2"], stdout=stream, check=True)
    with part.open() as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    if len(rows) != BLOCKS or int(rows[-1]["block"]) != BLOCKS-1:
        raise ValueError(f"Incomplete result: {part}")
    os.rename(part, out)
    print(out.name, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--workers", type=int, choices=(1, 2, 3, 4), default=1)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        jobs = [pool.submit(run, args.binary.resolve(), args.out, length, time, i)
                for length in LENGTHS for time in (2*length, 4*length) for i in range(4)]
        for job in jobs:
            job.result()
