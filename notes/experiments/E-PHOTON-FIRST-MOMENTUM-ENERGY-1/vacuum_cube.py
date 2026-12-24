"""Long-time magnetic spectroscopy on the spatial cube with side four."""
import argparse
import csv
import math
from pathlib import Path
import subprocess
import sys
import numpy as np
from analyze import BLOCKS, PLANES, STARTS, error, load_chains, rhat


TIMES = (16, 32, 64, 128)


def take_sample(binary, directory, t, i):
    start = STARTS[i]
    directory.mkdir(exist_ok=True, parents=True)
    dest = directory / f"L4-T{t}-{start}.tsv"
    args = [binary, "4", str(t), start, str(613900000 + 1619*t + 37*i),
            "4096", str(BLOCKS), "128", "4"]
    with dest.open("x") as out:
        subprocess.run(args, stdout=out, check=True)
    print(dest.name, flush=True)


def moments(root, t):
    data = load_chains(root, 4, t)
    keys = ["plaquette", *(f"poly{i}" for i in range(4)),
            *(k+p for k in ("wind", "flux", "global") for p in PLANES),
            *(f"{s}{i}" for s in ("C", "X", "B") for i in range(5))]
    gates = {k: rhat(data[k]) for k in keys}
    moves = int(min(float(min(data["moves"+p].sum(axis=1))) for p in PLANES))
    failed = [k for k,val in gates.items() if val > 1.10]
    if moves < 8:
        failed.append("plane-mobility")
    m = [data[f"C{lag}"] for lag in range(5)]
    return failed, max(gates.values()), moves, np.array([x.mean() for x in m]), np.array([error(x) for x in m])


def analyze(root, purity):
    table = {t: moments(root, t) for t in TIMES}
    print("T\tgate\tmax_Rhat\tmin_changes\tfailed")
    for t, (fail, rank, moves, _, _) in table.items():
        print(t, "STOP_MIXING" if fail else "PASS", f"{rank:.8g}", moves, ",".join(fail) or "-", sep="\t")
    if purity is None or not 0.5 < purity < 1:
        print("STOP_PURITY")
        return
    s = 16
    b = (1+math.sqrt(2*purity-1))/2
    a = (1-b)/b
    gap = -math.log(a)/s
    print("T\tgap_lo\tedge_hi\tEcut\tweight_lo")
    for t in (32, 64, 128):
        if table[s][0] or table[t][0]:
            continue
        _, _, _, c, e = table[t]
        upper = c + 3*e
        short_upper = table[s][3] + 3*table[s][4]
        lower = c - 3*e - a**(t//s - 1)/b * short_upper - np.exp(-(t-np.arange(5))*gap) * upper[0]
        if lower[3] <= 0 or upper[1] <= 0 or upper[0] <= 0:
            print(t, "STOP_SIGNAL", sep="\t")
            continue
        edge = -0.5*math.log(lower[3]/upper[1])
        rmax = math.exp(-gap)
        for v in (1.05, 1.5, 2.):
            cut = 2*math.asinh(v*math.sin(math.pi/4))
            z = math.exp(-cut)
            weight = max(0., (lower[3]-z*z*upper[1])/(upper[0]*rmax*(rmax*rmax-z*z))) if rmax>z else 0.
            print(t,f"{gap:.8g}",f"{edge:.8g}",f"{cut:.8g}",f"{weight:.8g}", sep="\t")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="cmd", required=True)
    run = subs.add_parser("run")
    run.add_argument("binary", type=Path)
    run.add_argument("out", type=Path)
    run.add_argument("t", type=int, choices=TIMES)
    run.add_argument("start_index", type=int, choices=range(4))
    report = subs.add_parser("analyze")
    report.add_argument("directory", type=Path)
    report.add_argument("--purity-lower", type=float)
    args = parser.parse_args()
    if args.cmd == "run":
        take_sample(args.binary.resolve(), args.out, args.t, args.start_index)
    else:
        analyze(args.directory, args.purity_lower)
