"""Independent winding recovery. Run one geometry at a time, then evaluate its gates."""
import argparse
from pathlib import Path
import subprocess
import numpy as np
from analyze import BLOCKS, STARTS, PLANES, load_chains, rhat, bound

RUNGS = {(4,32):32, (4,64):48, (4,128):64, (6,12):40, (6,24):56,
         (8,16):56, (8,32):72, (10,20):72, (12,24):88}


def report(out, length, time):
    m = RUNGS[length, time]
    x = load_chains(out, length, time)
    keys = ["plaquette", *(f"poly{i}" for i in range(4)), "global_norm2",
            *(k+p for k in ("wind", "flux", "global") for p in PLANES),
            *(f"{s}{i}" for s in ("C", "B", "X") for i in range(5))]
    rs = {k:rhat(x[k]) for k in keys}
    failed = [k for k in keys if rs[k]>1.10]
    moves = min(int(min(x["moves"+p].sum(axis=1))) for p in PLANES)
    if moves < 8: failed.append("plane-mobility")
    trips = x["roundtrips"].sum(axis=1).astype(int)
    changed = x["trips_changed"].sum(axis=1).astype(int)
    coherent = x["sector_changes"].sum(axis=1).astype(int)
    swaps = min(float(min(x["swap"+str(i)].sum(axis=1)/x["try"+str(i)].sum(axis=1))) for i in range(m))
    if min(trips) < 4: failed.append("roundtrips")
    if swaps < .05: failed.append("swap-acceptance")
    if min(coherent) < 8 or min(changed) < 1: failed.append("coherent-mobility")
    print("L T status max_Rhat min_plane_moves min_swap roundtrips_per_start changed_trips_per_start coherent_changes_per_start E_central E_adverse frac_v1.5 frac_v2 failed")
    print(length, time, "STOP_MIXING" if failed else "PASS", f"{max(rs.values()):.6f}",
          moves, f"{swaps:.6f}", *[",".join(map(str,a)) for a in (trips,changed,coherent)],
          *[f"{v:.8f}" for v in bound(x,length,time)], ",".join(failed) or "-")
    return not failed


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out", type=Path)
    p.add_argument("length", type=int)
    p.add_argument("time", type=int)
    p.add_argument("--binary", type=Path)
    p.add_argument("--start", type=int, choices=range(4))
    a = p.parse_args()
    m = RUNGS[a.length,a.time]
    if a.start is None:
        report(a.out, a.length, a.time)
    else:
        if a.binary is None: p.error("--binary is required to generate a stream")
        a.out.mkdir(parents=True,exist_ok=True)
        dest = a.out/f"L{a.length}-T{a.time}-{STARTS[a.start]}.tsv"
        part = dest.with_suffix(".part")
        if dest.exists(): p.error("complete file already exists")
        with part.open("x") as f:
            seed = 734902001+239017*a.length+2203*a.time+43*a.start
            subprocess.run(list(map(str,(a.binary.resolve(),a.length,a.time,STARTS[a.start],seed,
                                        4096,BLOCKS,64,2,m))),stdout=f,check=True)
        part.rename(dest)
        print(dest.name,flush=True)
