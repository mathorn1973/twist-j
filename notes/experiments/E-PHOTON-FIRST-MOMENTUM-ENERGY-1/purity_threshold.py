"""Find the independent purity lower bound needed by the registered vacuum-weight test."""
import argparse
import math
from pathlib import Path
from orbit_analysis import result
from vacuum_cube import moments


def critical(t, cutoff, base, long):
    if base[0] or long[0]:
        return math.nan
    _, _, _, short_c, short_se = base
    _, _, _, c, se = long
    upper = c + 3*se
    k = t // 16
    def margin(p):
        b = (1+math.sqrt(2*p-1))/2
        a = (1-b)/b
        lower3 = (c[3] - 3*se[3] - (a**(k-1)/b)*(short_c[3]+3*short_se[3])
                  - a**((t-3)/16)*upper[0])
        return lower3 - math.exp(-2*cutoff)*upper[1]
    lo, hi = .5, 1.
    if margin(hi) <= 0:
        return math.nan
    for _ in range(52):
        mid = (lo+hi)/2
        if margin(mid)>0:
            hi = mid
        else:
            lo = mid
    return hi


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("orbit_blocks", type=Path)
    root = p.parse_args().orbit_blocks
    if result(root, 16)[2] != "PASS":
        raise SystemExit("STOP on baseline")
    baseline = moments(root, 16)
    print("T\tvelocity_cut\tE_window\tneeded_purity_L4_s16")
    for t in (32,64,128):
        if result(root,t)[2] != "PASS":
            continue
        for v in (1.05,1.5,2.):
            e = 2*math.asinh(v*math.sin(math.pi/4))
            threshold = critical(t,e,baseline,moments(root,t))
            print(f"{t}\t{v:g}\t{e:.9g}\t{threshold:.9g}")
