"""Absolute spectral weight for the same sine witness used by the cubic experiments."""
import argparse
import math
from pathlib import Path
from analyze import error, h, load_chains


def strength(path, size, time, v):
    c = load_chains(path, size, time)
    m0 = c["C0"]
    d1 = c["C1"] - c["C2"]
    d2 = c["C2"] - c["C3"]
    cut = 2*math.asinh(v*math.sin(math.pi/size))
    hc = h(time, cut)
    numerator = d2 - hc*d1
    scale = 4/(h(time,0)-hc)
    lower = max(0., (numerator.mean()-3*error(numerator))*scale)
    return cut, m0.mean(), error(m0), lower, lower / (m0.mean()+3*error(m0))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("blocks", type=Path)
    p.add_argument("groups", nargs="+", help="comma-separated L,T coordinates")
    a=p.parse_args()
    print("L\tT\tspeed_cut\tE_cut\tC0\tSE_C0\tabs_weight_lower\tfraction_lower")
    for group in a.groups:
        size,time=map(int,group.split(","))
        for v in (1.5,2.):
            print(size,time,v,*[f"{x:.9g}" for x in strength(a.blocks,size,time,v)],sep="\t")
