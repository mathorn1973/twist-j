"""Run one named independent long flux-window chain; reruns preserve completed measurements."""
import argparse
import gzip
import os
from pathlib import Path
import shutil
import subprocess
import json
parser=argparse.ArgumentParser()
parser.add_argument('binary',type=Path)
parser.add_argument('output',type=Path)
parser.add_argument('time',type=int,choices=(8,16,32))
parser.add_argument('index',type=int,choices=range(4))
parser.add_argument('--previous',type=Path)
a=parser.parse_args()
if a.time==32:
    decision=json.loads(a.previous.read_text()) if a.previous else {}
    if decision.get('time')!=16 or decision.get('gate')!='PASS' or decision.get('long') is not True:
        parser.error('long T32 requires the long T16 gate')
a.output.mkdir(parents=True,exist_ok=True)
start=('cold','hot','winding01','winding03')[a.index]
path=a.output/f'L8-T{a.time}-{start}.tsv.gz'
if path.exists():raise SystemExit('Complete stream already exists')
pending=path.with_suffix('.partial')
cmd=[str(a.binary.resolve()),'8',str(a.time),str(35983111223+98171*a.time+743*a.index),start,'8192','64','128','12','18','20','640']
with pending.open('xb') as raw:
    with gzip.GzipFile(filename='',fileobj=raw,mode='wb',compresslevel=1,mtime=0) as output:
        with subprocess.Popen(cmd,stdout=subprocess.PIPE) as proc:
            shutil.copyfileobj(proc.stdout,output)
            if proc.wait():raise SystemExit('Sampling failed')
os.rename(pending,path)
print(path.name,flush=True)
