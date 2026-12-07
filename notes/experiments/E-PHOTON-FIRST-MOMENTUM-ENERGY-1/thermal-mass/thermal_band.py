"""Retrospective positive periodic-trace band witness on the 8^4 lattice."""
import csv,gzip,json,math,pathlib,sys
import numpy as np
exp=pathlib.Path(sys.argv[1]).resolve();sys.path.insert(0,str(exp));from analyze import error
S=(math.sin(math.pi/8))**2

def cap(a,b):
    # Consecutive interval boxes enclose every z in [a,b]. T4 is increasing.
    n=8192;best=0.
    for i in range(n):
        z=a+(b-a)*i/n;t=z-1;d=1+t*(16+t*(40+t*(32+8*t)))
        best=max(best,(b-a)**2*((i+1)/n)*(1-i/n)/d)
    return best*(1+1e-12)+1e-15

def table(data):
    rows=[];C0=data[0];upper0=C0.mean()+3*error(C0)
    for lo,hi in [(0,1.1),(0,1.15),(0,1.2),(0,1.25),(0,1.5),(.5,1.5),(.65,1.5),(.75,1.5),(.75,1.25),(.8,1.3),(0,2)]:
        a=1+2*S*lo**2;b=1+2*S*hi**2
        f=(a+b)*data[3]-.5*data[2]-(.5+a*b)*data[4]
        norm=cap(a,b);lower=f.mean()-3*error(f)
        rows.append([lo,hi,float(f.mean()),float(error(f)),float(max(0.,lower)/(norm*upper0))])
    return rows

if __name__=='__main__':
    for name in sys.argv[2:]:
        root=pathlib.Path(name)
        if (root/'L8-T8-cold.tsv').is_file() or (root/'L8-T8-cold.tsv.gz').is_file():
            all_rows=[]
            for tag in ('cold','hot','winding01','winding03'):
                base=root/f'L8-T8-{tag}.tsv'
                if base.exists():stream=base.open()
                else:stream=gzip.open(base.with_suffix('.tsv.gz'),'rt')
                with stream:rows=list(csv.DictReader(stream,delimiter='\t'))
                if [int(row['block']) for row in rows]!=list(range(64)):raise ValueError('Requires 64 ordered aperture blocks per start')
                all_rows.append(rows)
            d=[np.array([[float(r[f'C{i}']) for r in rows] for rows in all_rows]) for i in range(5)];print(root.name,'native_aperture')
            print(' '.join(f'({a:g},{b:g})={f:.4f}' for a,b,_,__,f in table(d)));continue
        r=[json.loads(p.read_text()) for p in sorted(pathlib.Path(name).glob('L8-T8-*.json')) if not '-hist.' in p.name and not '-decision' in p.name];
        if len(r)!=4:raise ValueError('four full geometries are required')
        if 'native0' in r[0] and 'native1' in r[0]:
            for row in r:
                row['paired_native']={f'C{i}':((np.array(row['native0'][f'C{i}'])+np.array(row['native1'][f'C{i}']))/2).tolist() for i in range(5)}
        for k in ('paired_native','native0','native1','direct','stratified'):
            if k not in r[0]:continue
            c=[np.array([v[k][f'C{i}'] for v in r]) for i in range(5)];print(pathlib.Path(name).name,k)
            print(' '.join(f'({a:g},{b:g})={f:.4f}' for a,b,_,__,f in table(c)))
