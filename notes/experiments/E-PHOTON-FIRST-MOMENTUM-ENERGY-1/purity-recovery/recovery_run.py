"""Run independent equilibrium ladders, preserving one directory per start."""
from pathlib import Path
import argparse
import subprocess

PARAMS={"control":((3,1,1,3),10,8,1024,64,64),
        "L4":((4,4,4,16),32,16,2048,64,384)}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("target",choices=PARAMS)
    p.add_argument("output",type=Path)
    p.add_argument("--binary",required=True,type=Path)
    p.add_argument("--worker",type=int,default=0)
    p.add_argument("--workers",type=int,choices=(1,2,3,4),default=1)
    a=p.parse_args()
    assert 0<=a.worker<a.workers
    d,n,starts,burn,blocks,width=PARAMS[a.target]
    for c in range(a.worker,starts,a.workers):
        dest=a.output/a.target/f"ladder-{c:02}"
        if dest.exists(): continue
        partial=dest.with_suffix(".partial")
        subprocess.run([str(a.binary.resolve()),*map(str,(*d,n,c,burn,blocks,width)),str(partial)],check=True)
        partial.rename(dest)

if __name__=="__main__": main()
