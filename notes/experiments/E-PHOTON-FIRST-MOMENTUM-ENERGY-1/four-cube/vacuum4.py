"""Check finite physical cubic vacuum bounds using exact rational stress arithmetic."""
import csv
import hashlib
import json
import sys
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

STARTS=('cold','hot','winding01','winding03')


def sqrt_hi(x):
    scale=10**16
    return Q(isqrt((x*scale*scale).__floor__())+1,scale)


def expneg(x):
    t=total=Q(1)
    for k in range(1,101):
        t *= -x/k
        total += t
    return total-t*x/101,total


def avg(x):
    return sum(x)/len(x)


def variance(x):
    m=avg(x)
    return sum((v-m)**2 for v in x)/(len(x)-1)


def interval(streams,coeff):
    streams=[[sum(c*v for c,v in zip(coeff,row)) for row in chain] for chain in streams]
    n=len(streams)
    mean=avg([avg(row) for row in streams])
    variances=[variance([avg(c) for c in streams])/n]
    for width in (1,2,4,8,16):
        groups=[[avg(c[j:j+width]) for j in range(0,len(c),width)] for c in streams]
        variances.append(sum(variance(x)/len(x) for x in groups)/n**2)
    err=sqrt_hi(max(variances))
    return mean-3*err,mean+3*err


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def check(base):
    sewing_file=base/'purity-recovery'/'L4-result.json'
    assert digest(sewing_file)=='8031621c8cc093583beb858ead1c20cb0ae9ec0fef4a8b299e26253725e4de32'
    sewing=json.loads(sewing_file.read_text(),parse_float=Q)
    p=Q('.59004934420')
    assert sewing['accepted'] and sewing['qualifies'] and sewing['lower_P']>=p>Q(1,2)
    with (base/'orbit-results.tsv').open() as f:
        assert {int(row['T']) for row in csv.DictReader(f,delimiter='\t') if row['gate']=='PASS'}=={16,32,64,128}
    hashes=dict(line.strip().split('  ')[::-1] for line in
                (Path(__file__).resolve().parent/'packing4-inputs.sha256').read_text().splitlines())
    def load(time):
        groups=[]
        for tag in STARTS:
            path=base/'orbit-blocks'/f'L4-T{time}-{tag}.tsv'
            assert digest(path)==hashes[path.name]
            with path.open() as f:
                rows=list(csv.DictReader(f,delimiter='\t'))
            assert [int(row['block']) for row in rows]==list(range(64))
            groups.append([[Q(row[f'C{k}']) for k in range(5)] for row in rows])
        return groups
    c16,c128=load(16),load(128)
    # Check conservative rational endpoints by monotone polynomials.
    R=Q('.404119335')
    assert p > (1+R*R)/(1+R)**2
    gamma=Q('.002471562')
    assert gamma>R**7*(1+R)
    budget=Q('.025577907')
    bound=lambda t:(1+12*t*t)/(1+12*t)**2
    assert p>bound(budget)
    b=Q('.795228')
    assert p>bound(expneg(16*Q('.22912664'))[0]) and b**16>budget
    u0=interval(c128,[1,0,0,0,0])[1]
    print('twelvefold transverse floor E > 0.22912664; sum of distinct first-star r^16 < 0.025577907')

    # Quadratic majorant H>=max(G,0) on all r>=0, including backward pairs.
    h=Q('.262633')
    assert expneg(Q('1.337'))[1]<h
    k,z=Q(3,2),Q('.78')*h
    assert (h-2*k*z)**2<=4*(k-1)*k*z*z
    g=[0,-h,1,0,0]; major=[k*z*z,-2*k*z,k,0,0]
    numerator=interval(c128,g)[0]-gamma*interval(c16,major)[1]
    assert numerator/(u0*b*(b-h))>Q('.00011')
    print('E < 1.337: normalized equal-time vacuum weight > 0.00011; visible edge < 1.337')

    for e,h,v,reported in (('1.38','.251579','1','.0227'),
                            ('1.40','.246597','1.2','.0458'),
                            ('1.45','.234571','1.45','.1204'),
                            ('1.50','.223131','1.45','.1970')):
        h,v=Q(h),Q(v)
        assert expneg(Q(e))[1]<h
        g=[0,-h,1+2*v*h,-2*v-v*v*h,v*v]
        major=[0,0,1,-2*v,v*v]
        num=interval(c128,g)[0]-gamma*interval(c16,major)[1]
        # Upper bound G on every subinterval of the whole true support above h.
        cap=Q(0)
        for j in range(2048):
            left=h+(b-h)*j/2048;right=h+(b-h)*(j+1)/2048
            cap=max(cap,right*(right-h)*max((1-v*left)**2,(1-v*right)**2))
        assert num/(u0*cap)>Q(reported)
        print(f'E < {e}: normalized equal-time vacuum weight > {reported}')

    def unit(i):return [int(j==i) for j in range(5)]
    u1=interval(c128,unit(1))[1]
    l1=interval(c128,unit(1))[0]-gamma*interval(c16,unit(1))[1]
    l2=interval(c128,unit(2))[0]-gamma*interval(c16,unit(2))[1]
    m16=(l1/u0)*(l2/u1)**15
    assert (m16-expneg(Q(24))[1])/budget>Q('0.000000012')
    # The same simple trace counting that is useful at L=6 is weak at s=16.
    assert budget/expneg(16*Q('1.337'))[0] < 50_000_000
    print('E < 1.50: some single line has weight > 1.2e-8; no first-line assignment')


if __name__=='__main__':
    base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
    check(base)
