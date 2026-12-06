"""Losslessly transcode each complete heated-neutral run and bind its native SHA-256."""
import argparse
from itertools import islice
import json
import hashlib
import lzma
from pathlib import Path

FILES=('endpoint.tsv','nodes.tsv','fast.tsv')
CHUNK=2048


def digest(path):
    s=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):s.update(b)
    return s.hexdigest()


def pack(start,archive):
    record={}
    with lzma.open(archive,'xb',preset=4) as out:
        out.write(b'HEATED-FLUX-COLUMNS v1\n')
        for name in FILES:
            source=start/name
            h=hashlib.sha256();total=0
            with source.open('rb') as f:
                header=f.readline();h.update(header)
                assert header.endswith(b'\n') and b' '.join(header.split())+b'\n'==header
                fields=header.split()
                out.write(name.encode()+b'\n'+header)
                while lines:=list(islice(f,CHUNK)):
                    body=[]
                    for line in lines:
                        words=line.split()
                        if len(words)!=len(fields) or b' '.join(words)+b'\n'!=line:
                            raise ValueError('Source is not a rectangular canonical native TSV')
                        body.append(words);h.update(line)
                    out.write(str(len(body)).encode()+b'\n')
                    for col in zip(*body):
                        out.write(b' '.join(col)+b'\n')
                    total+=len(body)
                out.write(b'0\n')
            record[name]={'sha256':h.hexdigest(),'bytes':source.stat().st_size,'rows':total,'columns':len(fields)}
    return {'raw':record,'archive_sha256':digest(archive),'archive_bytes':archive.stat().st_size}


def unpack(archive,record,start):
    if digest(archive)!=record['archive_sha256'] or archive.stat().st_size!=record['archive_bytes']:
        raise ValueError('Archive digest mismatch')
    start.mkdir(parents=True)
    with lzma.open(archive,'rb') as stream:
        assert stream.readline()==b'HEATED-FLUX-COLUMNS v1\n'
        for name in FILES:
            assert stream.readline().decode()==name+'\n'
            header=stream.readline()
            rec=record['raw'][name];nf=len(header.split())
            assert rec['columns']==nf and 1<=nf<=512
            rows=0;dest=start/name
            with dest.open('xb') as out:
                out.write(header)
                while n:=int(stream.readline()):
                    assert 1<=n<=CHUNK and rows+n<=rec['rows']
                    cols=[stream.readline().split() for _ in range(nf)]
                    if any(len(c)!=n for c in cols):raise ValueError('Incomplete archive chunk')
                    for line in zip(*cols):out.write(b' '.join(line)+b'\n')
                    rows+=n
            if rows!=rec['rows'] or dest.stat().st_size!=rec['bytes'] or digest(dest)!=rec['sha256']:
                raise ValueError('Original row count or byte digest mismatch')
        if stream.read(1):raise ValueError('Extra compressed payload')


def prepare(target,raw,out,summary):
    s=json.loads(summary.read_text())
    if s['target']!=target or s['ensemble']!='center-neutral-heated-s8':raise ValueError('Wrong native summary')
    out.mkdir(parents=True)
    m={'format':1,'ensemble':s['ensemble'],'target':target,'streams':{},'source_commit':'a5b1527fafce1fcf2393eae3952a52757893e721','refinement_commit':'834d7b2f711c4d1197aeaeff085a099fd2313f25'}
    for i in range(8):
        archive=out/f'start-{i}.xz'
        m['streams'][f'start-{i}']=pack(raw/target/f'start-{i}',archive)
    (out/'summary.json').write_bytes(summary.read_bytes())
    m['summary_sha256']=digest(out/'summary.json')
    (out/'ledger.json').write_text(json.dumps(m,sort_keys=True,indent=2)+'\n')
    return m


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('target',choices=('control','cube8'));p.add_argument('raw',type=Path)
    p.add_argument('summary',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();prepare(a.target,a.raw,a.out,a.summary)
