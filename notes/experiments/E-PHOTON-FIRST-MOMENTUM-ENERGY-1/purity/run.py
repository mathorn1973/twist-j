"""One single-threaded replica-sewing stream at a time."""
import argparse
from pathlib import Path
import subprocess

PARAMS = {"control": ((3,1,1,3), 10, 4, 1024, 64, 64),
          "L4": ((4,4,4,16), 32, 8, 1024, 64, 64),
          "L8": ((8,8,8,32), 64, 8, 1024, 64, 64)}
BASE = Path(__file__).resolve().parent

def main():
    p=argparse.ArgumentParser()
    p.add_argument("target",choices=PARAMS)
    p.add_argument("output",type=Path)
    p.add_argument("--binary",type=Path,required=True)
    p.add_argument("--worker",type=int,default=0)
    p.add_argument("--workers",type=int,default=1,choices=(1,2,3,4))
    args=p.parse_args()
    assert 0<=args.worker<args.workers
    shape,n,starts,burn,nb,width=PARAMS[args.target]
    dest=args.output/args.target
    dest.mkdir(exist_ok=True,parents=True)
    for j in range(n+1):
        for c in range(starts):
            if (j*starts+c)%args.workers != args.worker: continue
            out=dest/f"node-{j:02}-start-{c}.txt"
            if out.exists(): continue
            partial=out.with_suffix(".partial")
            seed=12061349+10000019*shape[0]+97483*j+1201*c
            cmd=[str(args.binary.resolve()),*map(str,(*shape,j,n,seed,c,burn,nb,width)),str(partial)]
            subprocess.run(cmd,check=True)
            partial.rename(out)

if __name__=="__main__":main()
