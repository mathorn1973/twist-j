"""Project the eight fixed starts, bind their native summary and seal the public checksums."""
import argparse
import json
from pathlib import Path
import shutil
from project import project,sha

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('ensemble',choices=('full','neutral'));p.add_argument('raw',type=Path)
    p.add_argument('summary',type=Path);p.add_argument('out',type=Path);a=p.parse_args()
    summary=json.loads(a.summary.read_text())
    assert (a.ensemble=='neutral')==(summary.get('ensemble')=='center-neutral')
    for start in range(8):project(a.ensemble,a.raw,a.out,start,summary['target'])
    shutil.copyfile(a.summary,a.out/'summary.json')
    files=sorted([*(a.out.glob('start-*')),a.out/'summary.json'],key=lambda p:p.name)
    (a.out/'SHA256SUMS').write_text(''.join(f'{sha(p)}  {p.name}\n' for p in files))
