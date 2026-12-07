"""Run one preassigned joined stream; write only original, complete gzip records."""
from pathlib import Path
import argparse,gzip,os,shutil,subprocess
STARTS=('cold','hot','winding01','winding03')
M={8:24,16:32,32:48}
WARM,BLOCKS,BATCH,STRIDE=8192,64,96,8
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('binary',type=Path);p.add_argument('output',type=Path)
    p.add_argument('time',type=int,choices=M);p.add_argument('index',type=int,choices=range(4))
    a=p.parse_args();name=STARTS[a.index];t=a.time;a.output.mkdir(exist_ok=True,parents=True)
    if t==32:
        import json
        if json.loads((a.output/'T16.json').read_text())['gate']!='PASS':raise ValueError('T32 requires passing T16')
    f=a.output/f'L8-T{t}-{name}.tsv.gz';tmp=f.with_suffix('.partial')
    if f.exists():raise FileExistsError(f)
    cmd=[a.binary.resolve(),8,t,name,1279310007+13043*t+761*a.index,WARM,BLOCKS,BATCH,STRIDE,M[t],18,20]
    with tmp.open('xb') as file:
        with gzip.GzipFile(fileobj=file,mode='wb',compresslevel=1,mtime=0,filename='') as target:
            with subprocess.Popen(list(map(str,cmd)),stdout=subprocess.PIPE) as run:
                shutil.copyfileobj(run.stdout,target)
                if run.wait():raise RuntimeError('incomplete sampler')
    os.rename(tmp,f)
    print(f,flush=True)
