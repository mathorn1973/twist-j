"""Complete sector sums on a periodic 2 by 2 by 1 by 1 native gauge cell complex."""
from itertools import product
from fractions import Fraction

ZERO=(0,0)
ONE=(1,0)


def plus(a,b):
    return a[0]+b[0], a[1]+b[1]


def times(a,b):
    return a[0]*b[0]+5*a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def prod(xs):
    s=ONE
    for x in xs:
        s=times(s,x)
    return s


def total(xs):
    a=b=0
    for c,d in xs:
        a+=c
        b+=d
    return a,b


def five(a,b,c):
    return a,b,c,c,b


# Twice 2*cos(2*pi*k/5), used together with a twice-weighted zero term.
COS4=five((4,0),(-1,1),(-1,-1))


def fourier(w,k):
    assert w[1]==w[4] and w[2]==w[3]
    return total((times((2,0),w[0]),times(COS4[k],w[1]),times(COS4[2*k%5],w[2])))


def sheet(w):
    return [prod([v]*4) for v in w]


def unconstrained(w):
    counts=[ONE,ZERO,ZERO,ZERO,ZERO]
    for _ in range(4):
        counts=[total(times(counts[(k-i)%5],w[i]) for i in range(5)) for k in range(5)]
    return counts


def flows(wx,wy):
    # The two noncollapsed directions support integer-mod-five conserved links.
    # A face-height potential with one fixed height generates every boundary once.
    table=[]
    for hx in range(5):
        row=[]
        for hy in range(5):
            states=[]
            labels=set()
            for heights in product(range(5),repeat=3):
                h=(0,)+heights
                xs=[(h[i]-h[i^2]+(hx if i<2 else 0))%5 for i in range(4)]
                ys=[(h[i^1]-h[i]+(hy if not i%2 else 0))%5 for i in range(4)]
                assert all((xs[i]-xs[i^1]+ys[i]-ys[i^2])%5==0 for i in range(4))
                assert (xs[0]+xs[2])%5==hx and (ys[0]+ys[1])%5==hy
                labels.add(tuple(xs+ys))
                states.append(prod([wx[k] for k in xs]+[wy[k] for k in ys]))
            assert len(labels)==125
            row.append(total(states))
        table.append(row)
    # Rank of divergence is V-1: 25*125=5^(8-3).
    return table


def transform2(table):
    rows=[[fourier(r,j) for j in range(5)] for r in table]
    return [[fourier([r[j] for r in rows],i) for j in range(5)] for i in range(5)]


def blocks(weights):
    a,b,c,d,e,f=weights
    return sheet(a),flows(b,d),flows(c,e),unconstrained(f)


def weight(block,h):
    a,b,c,d,e,f=h
    one,two,three,four=block
    return prod([one[a],two[b][d],three[c][e],four[f]])


def star(h):
    a,b,c,d,e,f=h
    return f,-e%5,d,c,-b%5,a


def full_check(ws):
    native=blocks(ws)
    transformed=tuple(tuple(fourier(w,k) for k in range(5)) for w in ws)
    dual=blocks(tuple(transformed[i] for i in (5,4,3,2,1,0)))
    a,b,c,d=native
    char=([fourier(a,k) for k in range(5)],transform2(b),transform2(c),[fourier(d,k) for k in range(5)])
    empty=(0,)*6
    z=weight(char,empty)
    dz=weight(dual,empty)
    totals=[ZERO]*7
    for h in product(range(5),repeat=6):
        assert times(weight(char,h),dz)==times(z,weight(dual,star(h)))
        k=sum(v!=0 for v in h)
        totals[k]=plus(totals[k],weight(native,h))
    assert z==times((64,0),total(totals))
    return totals


def test_fixed(w):
    hist=full_check([w]*6)
    assert times((125,0),hist[0])==total(hist)
    tilted=[times(h,prod([(-1,1)]*k+[(4,0)]*(6-k))) for k,h in enumerate(hist)]
    assert total(times((5*k-15,3),h) for k,h in enumerate(tilted))==ZERO


if __name__=='__main__':
    born=five((2,0),ONE,ZERO)
    native=full_check([born]*6)
    assert all(q==0 for p,q in native)
    p=Fraction(native[0][0],total(native)[0])
    print('Born P(H=0) on 2x2x1x1:',p,'; reciprocal profile:',1/(15625*p))
    het=[five((7+i,0),(1+i%3,0),(i%2,0)) for i in range(6)]
    full_check(het)
    print('All 15625 character ratios passed at the native Born point and for six different face profiles.')
    test_fixed(five((2,0),(-1,1),ZERO))
    test_fixed(five((4,0),(-1,1),(-1,1)))
    print('Self-dual ternary endpoint and interior: P(H=0)=1/125; tilted mean = 3*(1-1/sqrt(5)).')
