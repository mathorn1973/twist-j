"""Execute the two prospectively fixed geometries, preserving every complete stream."""
from pathlib import Path
import argparse
import gzip
import os
import subprocess
import shutil
parser=argparse.ArgumentParser()
parser.add_argument('binary',type=Path)
parser.add_argument('output',type=Path)
args=parser.parse_args()
args.output.mkdir(parents=True,exist_ok=True)
for t in (8,16):
    for i,start in enumerate(('cold','hot','winding01','winding03')):
        name=args.output/f'L8-T{t}-{start}.tsv.gz'
        if name.exists(): continue
        pending=name.with_suffix('.partial')
        with pending.open('xb') as raw:
            with gzip.GzipFile(fileobj=raw,mode='wb',compresslevel=1,mtime=0,filename='') as target:
                cmd=[str(args.binary.resolve()),'8',str(t),str(762130019+8089*t+463*i),start,'4096','64','64','4','18','20','640']
                with subprocess.Popen(cmd,stdout=subprocess.PIPE) as task:
                    shutil.copyfileobj(task.stdout,target)
                    if task.wait()!=0: raise RuntimeError('simulation failed')
        os.rename(pending,name)
        print(name.name,flush=True)
