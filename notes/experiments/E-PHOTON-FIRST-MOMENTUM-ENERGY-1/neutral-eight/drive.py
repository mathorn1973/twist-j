"""Run one disjoint prospective ladder with an atomic exclusive claim and outputs."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess

# dims, intervals, starts, warm, measured, odds, endpoint stride, full sweep period
SETTINGS={'control':((3,1,1,3),8,8,1024,8192,1,4,1),
          'cube8':((8,8,8,16),64,8,3072,18432,1,8,4)}
SEED=(51206311,51306317,51406329,51506339,51606347,51706351,51806369,51906377)


def run(target, start, raw, binary):
    d,n,nstarts,burn,count,odds,stride,period=SETTINGS[target]
    if not 0<=start<nstarts:
        raise ValueError('Start outside frozen set')
    root=raw/target;root.mkdir(parents=True,exist_ok=True)
    final=root/f'start-{start}'
    if final.is_dir():
        raise RuntimeError('Complete start exists')
    # Independent starts can be submitted in any order and on different workers.
    lock=root/f'start-{start}.lock'
    lock.mkdir()
    tmp=root/f'start-{start}.partial'
    try:
        tmp.mkdir()
        if shutil.disk_usage(root).free<512*1024**2:
            raise RuntimeError('Insufficient free output space')
        with (tmp/'endpoint.tsv').open('x') as f:
            args=[*d,n,start,burn,count,SEED[start]+(0 if target=='cube8' else 38119),odds,stride,period,tmp/'nodes.tsv']
            subprocess.run([str(binary.resolve()),*map(str,args)],stdout=f,check=True)
        for file in ('endpoint.tsv','nodes.tsv'):
            if not (tmp/file).stat().st_size:
                raise ValueError('Empty output')
        os.rename(tmp,final)
    finally:
        lock.rmdir()


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('target',choices=SETTINGS);ap.add_argument('start',type=int)
    ap.add_argument('raw',type=Path);ap.add_argument('binary',type=Path)
    a=ap.parse_args();run(a.target,a.start,a.raw,a.binary)
