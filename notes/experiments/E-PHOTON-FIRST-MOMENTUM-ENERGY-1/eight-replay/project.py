"""Project one completed native stream and its gate statistics without rerunning sampling."""
import argparse
import csv
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import numpy as np

NORMS=((0,1,3),(2,4,5),(6,7,9),(8,10,11),tuple(range(12)))


def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1<<20),b''):h.update(block)
    return h.hexdigest()


def compressed(path, callback):
    tmp=path.with_suffix('.part')
    with tmp.open('wb') as f:
        with gzip.GzipFile(filename='',fileobj=f,mode='wb',mtime=0,compresslevel=9) as gz:
            with io.TextIOWrapper(gz,encoding='ascii',newline='') as text:callback(text)
    if tmp.stat().st_size>=5*1024**2:raise ValueError('Projection exceeds individual-file policy limit')
    os.replace(tmp,path)


def matrix(path):
    with path.open() as f:keys=f.readline().split()
    a=np.loadtxt(path,skiprows=1,ndmin=2)
    assert a.shape[1]==len(keys) and np.isfinite(a).all()
    return {k:a[:,j] for j,k in enumerate(keys)}


def halves(x,mask):
    vals=[]
    for indexes in np.array_split(np.arange(len(x)),2):
        a=x[indexes][mask[indexes]];n=len(a)
        vals.extend((n,format(float(a.mean()),'.17g') if n else '0',
                     format(float(a.var(ddof=1)),'.17g') if n>1 else '0'))
    return vals


def project(ensemble,raw,out,start,target='cube8'):
    begin=raw/target/f'start-{start}';out.mkdir(parents=True,exist_ok=True)
    src=begin/'endpoint.tsv';nodes=begin/'nodes.tsv'
    startname=f'start-{start}'
    keys=['t','sewn','walker0','walker1','trips',*(f'plane{i}' for i in range(12))]
    if ensemble=='neutral':keys += [f'twist{i}' for i in range(6)]
    if target=='cube8':keys += [f'{s}{j}' for s in 'CXB' for j in range(5)]
    endfile=out/f'{startname}-endpoint.tsv.gz'
    def endpoints(f):
        with src.open() as source:
            header=source.readline().split();indices=[header.index(k) for k in keys]
            f.write('\t'.join(keys)+'\n')
            for row in source:
                cells=row.split();f.write('\t'.join(cells[i] for i in indices)+'\n')
    compressed(endfile,endpoints)
    E=matrix(src);G=matrix(nodes);nn=int(G['node'].max())+1
    if not np.array_equal(G['node'],np.tile(np.arange(nn),len(G['node'])//nn)):raise ValueError('Unexpected node ordering')
    if not np.array_equal(G['t'],np.repeat(G['t'][::nn],nn)):raise ValueError('Unexpected node time')
    for k in G:G[k]=G[k].reshape(-1,nn)
    gt=G['t'].shape[0];et=len(E['sewn'])
    if gt%2 or et%2:raise ValueError('Odd split-Rhat length')
    stats=out/f'{startname}-gate-stats.tsv.gz'
    def gatefile(f):
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['gate','n','selected_a','mean_a','var_a','selected_b','mean_b','var_b'])
        alln=np.ones(gt,bool)
        def record(key,a,mask):
            w.writerow([key,len(mask)//2,*halves(a,mask)])
        for j in range(nn):
            def x(k):return G[k][:,j]
            for key in ('sewn','slope',*(f'plane{k}' for k in range(12)),*(f'flux{k}' for k in range(12))):
                a=x(key);record(f'{j}-{key}',a,alln)
                if key.startswith(('plane','flux')):record(f'{j}-{key}-squared',a*a,alln)
            for inds in NORMS:record(f'{j}-flux-norm-{inds}',sum(x('flux'+str(i))**2 for i in inds),alln)
        if ensemble=='neutral':
            for j in range(nn):
                for k in range(6):
                    z=G[f'twist{k}'][:,j]
                    for h in (1,2):
                        phase=2*np.pi*h*z/5
                        record(f'{j}-twist{k}-sin{h}',np.sin(phase),alln);record(f'{j}-twist{k}-cos{h}',np.cos(phase),alln)
        for bit in (0,1):
            sel=(E['sewn']==bit)
            allkeys=['energy',*(f'plane{i}' for i in range(12)),*(f'flux{i}' for i in range(12))]
            if target=='cube8':allkeys+=['plaquette',*(f'poly{i}' for i in range(4)),
                                         *(f'{k}{i}' for k in ('wind','global','global_sq') for i in range(6)),'global_norm2',
                                         *(f'{k}{i}' for k in 'CXB' for i in range(5))]
            for key in allkeys:
                a=E[key];record(f'end-{bit}-{key}',a,sel)
                if key.startswith(('plane','flux')):record(f'end-{bit}-{key}-squared',a*a,sel)
            if ensemble=='neutral':
                for k in range(3 if bit else 6):
                    z=(E[f'twist{k}']+E[f'twist{k+3}'])%5 if bit else E[f'twist{k}']
                    for a in range(5):record(f'end-{bit}-tw{k}-res{a}',(z==a).astype(float),sel)
    compressed(stats,gatefile)
    vals={'endpoint_rows':et,'node_rows_per_stage':gt,'stages':nn,'last_epoch':int(E['t'][-1]),'exchange_counts':[int(E['a'+str(j)][-1]) for j in range(nn-1)]}
    if target=='cube8':
        vals['global_norm2_max_abs_difference']=float(np.abs(E['global_norm2']-sum(E['global_sq'+str(i)] for i in range(6))).max())
        vals['all_plane_and_coherent_Jensen_checked']=bool(all(np.all(E[f'wind{i}']+1e-10>=E[f'global_sq{i}']) and np.all(E[f'global_sq{i}']+1e-10>=E[f'global{i}']**2) for i in range(6)))
        vals['global_norm2_consistent']=bool(np.allclose(E['global_norm2'],sum(E['global_sq'+str(i)] for i in range(6)),rtol=1e-9,atol=1e-10))
    vals['primary']={p.name:{'sha256':sha(p),'bytes':p.stat().st_size} for p in (src,nodes)}
    vals['public']={p.name:{'sha256':sha(p),'bytes':p.stat().st_size} for p in (endfile,stats)}
    vals['ensemble']=ensemble;vals['target']=target;vals['start']=start
    (out/f'{startname}-ledger.json').write_text(json.dumps(vals,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('ensemble',choices=('full','neutral'));p.add_argument('raw',type=Path);p.add_argument('out',type=Path);p.add_argument('--start',type=int,choices=range(8));p.add_argument('--target',choices=('control','cube8'),default='cube8')
    a=p.parse_args()
    for i in (range(8) if a.start is None else [a.start]):project(a.ensemble,a.raw,a.out,i,a.target)
