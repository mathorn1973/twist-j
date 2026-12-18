"""Project historical streams and sufficient statistics for their original split-Rhat gates."""
import argparse
import csv
import hashlib
import shutil
from pathlib import Path
from statistics import mean, variance

ap = argparse.ArgumentParser()
ap.add_argument('direct', type=Path)
ap.add_argument('source', type=Path)
ap.add_argument('output', type=Path)
args=ap.parse_args()
for child in ('blocks','reports','gate_stats'):
    (args.output/child).mkdir(parents=True,exist_ok=True)

def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
    with p.open() as f: return list(csv.DictReader(f))
def writer(f):return csv.writer(f,delimiter='\t',lineterminator='\n')

with (args.output/'sources.tsv').open('w') as mf:
    record=writer(mf);record.writerow(['original_file','original_sha256','projection','projection_sha256'])
    for n in ('direct-36-report.txt','wind-72-report.txt','wind-72-sidecar.txt','qualified-recovery.json','raw-check-all.json'):
        source=args.source/n;target=args.output/'reports'/n
        shutil.copyfile(source,target);record.writerow([n,digest(source),str(target.relative_to(args.output)),digest(target)])
    for t in (36,72):
        for i in range(8):
            name=f'direct-36-{i}.csv' if t==36 else f'wind-72-{i}.csv.mag'
            p=(args.direct if t==36 else args.source)/name
            raw=rows(p)
            assert [int(r['block']) for r in raw]==list(range(96))
            tab=args.output/'blocks'/f'T{t}-chain{i}.tsv'
            with tab.open('w') as f:
                w=writer(f);w.writerow(['block','divisor',*[f'q{n}_lag{j}' for n in (1,2) for j in range(5)]])
                for r in raw:w.writerow([r['block'],r.get('hub','1'),*[r['m'+str(j)] for j in (*range(3,8),*range(19,24))]])
            record.writerow([name,digest(p),str(tab.relative_to(args.output)),digest(tab)])
            physical=(args.direct/f'direct-36-{i}.csv') if t==36 else args.source/f'wind-72-{i}.csv'
            phyrows=rows(physical)
            stat=args.output/'gate_stats'/f'T{t}-chain{i}.tsv'
            with stat.open('w') as f:
                w=writer(f);w.writerow(['stream','diagnostic','mean_half1','variance_half1','mean_half2','variance_half2','total_changes'])
                for label, original, keys in [
                    ('physical',phyrows,
                     [f'{k}{j}' for k in ('w','a','neg') for j in range(24)]
                     +[f'm{j}' for j in range(32 if t==36 else 54)]),
                    ('sidecar',raw,[] if t==36 else [f'm{j}' for j in range(32)])]:
                    for key in keys:
                        v=[float(r[key])/float(r.get('hub','1')) for r in original]
                        hi,lo=v[:48],v[48:]
                        w.writerow([label,key,repr(mean(hi)),repr(variance(hi)),repr(mean(lo)),repr(variance(lo)),'-'])
                for j in range(24):
                    key='changes'+str(j)
                    w.writerow(['physical',key,'','','','',int(sum(float(r[key]) for r in phyrows))])
            # Both physical and sidecar inputs (when present) contribute to this one sufficient-statistic table.
            record.writerow([physical.name,digest(physical),str(stat.relative_to(args.output)),digest(stat)])
            if t==72:record.writerow([name,digest(p),str(stat.relative_to(args.output)),digest(stat)])
