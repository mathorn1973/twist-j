"""Exact low-period sums and the native characteristic-five electric sectors."""

from itertools import combinations, product
import os
import resource
import sys


FACES=tuple(combinations(range(4),2))
SHARED=(0,0,0,0,1,2)
DISJOINT=(0,0,1,2,0,0)
PLUS=(1,0,2,2,0,1)
MINUS=(-1,0,2,2,0,1)
ZERO=(0,)*6


def guard():
    n=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*(1 if sys.platform=='darwin' else 1024)
    if n>256*1024**2:os._exit(137)


def ring(x,y,m=None):
    a,b=x;c,d=y
    out=(a*c+b*d,a*d+b*c-b*d)
    return out if m is None else tuple(v%m for v in out)


def literal_two(d):
    n=2 if any(d) else 1
    periods=[2 if any(d[k] for k in range(4) if k not in f) else 1 for f in FACES]
    result=[[0]*5 for _ in range(2)]
    for bits in product((-1,1),repeat=6*n):
        divergence=[0]*4
        for f,(i,j) in enumerate(FACES):
            v=bits[n*f]
            divergence[i]+=v-bits[n*f+d[j]]
            divergence[j]-=v-bits[n*f+d[i]]
        if any(x%5 for x in divergence):continue
        assert not any(divergence)
        h=[sum(bits[n*f:n*f+p])*pow(p,-1,5)%5 for f,p in enumerate(periods)]
        for k,q in enumerate((SHARED,DISJOINT)):
            index=sum(x*y for x,y in zip(q,h))%5
            result[k][index]+=1
    return result


def dyadic():
    const=literal_two((0,)*4)
    sums=[[-14*x for x in row] for row in const]
    for d in product((0,1),repeat=4):
        if not any(d):continue
        table=literal_two(d)
        for j in (0,1):sums[j]=[x+y for x,y in zip(sums[j],table[j])]
    calc=[]
    for row in sums:
        assert sum(row)==3832 and len(set(row[1:]))==1
        calc.append(row[0]-row[1])
    assert calc==[-348,-698]
    chars=((2,0),(0,1),(-1,-1),(-1,-1),(0,1))
    separate=[[0,0] for _ in range(2)]
    for k in product((-1,0,1),repeat=6):
        mat=[[0]*4 for _ in range(4)]
        for x,(i,j) in zip(k,FACES):mat[i][j],mat[j][i]=x,-x
        ways=1 if not any(k) else sum(any(d) and not any(sum(a*b for a,b in zip(row,d)) for row in mat)
                    for d in product((0,1),repeat=4))
        for j,q in enumerate((SHARED,DISJOINT)):
            value=(1,0)
            for x,flip in zip(q,k):
                if not flip:value=ring(value,chars[x%5])
            for z in range(2):separate[j][z]+=ways*value[z]
    assert separate==[[-348,0],[-698,0]] and (calc[0]-calc[1])%4==2


def ternary():
    # z is a fourth root of unity in the 9-adic coefficient ring.
    def exp9(x,e):
        a=(1,0)
        for _ in range(e):a=ring(a,x,9)
        return a
    z=exp9((2,1),27)
    assert ring(z,z,9)==(8,0) and exp9((4,0),27)==(1,0)
    assert exp9((1,-1),27)==tuple((-x)%9 for x in z)
    angles=(0,1,-1,-1,1)
    sources=(PLUS,MINUS,ZERO,SHARED,DISJOINT)
    tape=[(0,a,b) for a,b in product(range(5),repeat=2)]
    hist=[[0]*4 for _ in sources]
    nd=0
    for d in product(range(3),repeat=4):
        pivot=next((i for i in range(4) if d[i]),None)
        if pivot is None or d[pivot]!=1:continue
        nd+=1
        slots=[range(1) if i==pivot else range(25) for i in range(4)]
        tables=[]
        for f,(i,j) in enumerate(FACES):
            pairs={}
            for u,v in product(slots[i],slots[j]):
                field=[(tape[v][(s+d[i])%3]-tape[v][s]-tape[u][(s+d[j])%3]+tape[u][s])%5 for s in range(3)]
                pairs[u,v]=tuple(sum(angles[(x+q[f])%5] for x in field) for q in sources)
            tables.append(pairs)
        for a,b,c,e in product(*slots):
            six=(tables[0][a,b],tables[1][a,c],tables[2][a,e],tables[3][b,c],tables[4][b,e],tables[5][c,e])
            for j,parts in enumerate(zip(*six)):
                hist[j][sum(parts)%4]+=1
        guard()
    assert nd==40
    totals=[]
    for q,h in zip(sources,hist):
        count=[x*5**6 for x in h]
        count[(3*sum(angles[x%5] for x in q))%4]-=39*5**4
        totals.append(((count[0]-count[2])%9,(count[1]-count[3])%9))
    assert totals==[(1,0),(7,0),(4,0),(4,0),(1,0)]
    assert (totals[0][0]-totals[1][0])*pow(totals[2][0],-1,9)%9==3


def wedge(a,b):
    return tuple((a[i]*b[j]-a[j]*b[i])%5 for i,j in FACES)


def homology():
    hs=(1,1,0,0,0,0);hd=(1,0,0,0,0,1)
    pf=lambda q:(q[0]*q[5]-q[1]*q[4]+q[2]*q[3])%5
    assert [pf(q) for q in (SHARED,DISJOINT,PLUS,MINUS,hs,hd)]==[0,2,0,3,0,1]
    vectors=tuple(product(range(5),repeat=4))
    for a in vectors:
        if not any(a):continue
        allowed={wedge(a,b) for b in vectors}
        assert hd not in allowed
        assert (hs in allowed)==(a[1]==a[2] and a[3]==0)
    g=pow(2,25,125)
    assert g==57 and pow(pow(g,25,5)+2,3,5)==4


MOD=125
RADIX=2**32
CYCLE=RADIX**5-1


def digits(val):
    val%=CYCLE
    return tuple(val//RADIX**j%RADIX%MOD for j in range(5))


def packed(val):
    return sum(x*RADIX**j for j,x in enumerate(digits(val)))


def height_transfer(width):
    g=57
    bonds=[0]*5
    for first,second in product((-1,0,1),repeat=2):
        bonds[(first+second)%5]+=(g if first==0 else 1)*(g if second==0 else 1)*RADIX**(first%5)
    bonds=[packed(n) for n in bonds]
    answer=0
    for holonomy in range(5):
        rows=[]
        for diffs in product((-1,0,1),repeat=width):
            if sum(diffs)%5!=holonomy:continue
            heights=[0]
            for k in diffs[:-1]:heights.append((heights[-1]+k)%5)
            rows.append((heights,pow(g,diffs.count(0),MOD)))
        size=len(rows)
        assert 5*size*MOD**2<RADIX
        transfer=[]
        for before,wt in rows:
            row=[]
            for after,_ in rows:
                delta=[a-b for a,b in zip(after,before)]
                total=0
                for step in range(5):
                    local=wt
                    for d in delta:local=packed(local*bonds[(d+step)%5])
                    total+=local
                row.append(packed(total))
            transfer.append(row)
        m=transfer
        for _ in range(width-1):
            cols=list(zip(*transfer))
            m=[[packed(sum(a*b for a,b in zip(row,col))) for col in cols] for row in m]
        answer=packed(answer+sum(row[k] for k,row in enumerate(m)))
        guard()
    return digits(answer)


def current_transfer(width):
    # Directly solve for each row's horizontal flow; charge the new vertical links.
    b=[[0]*5 for _ in range(5)]
    for a,c in product((-1,0,1),repeat=2):
        b[(a+c)%5][a%5]+=(57 if a==0 else 1)*(57 if c==0 else 1)
    total=0
    for flux in range(5):
        states=[v for v in product((-1,0,1),repeat=width) if sum(v)%5==flux]
        transfer=[]
        for before in states:
            row=[]
            for after in states:
                wt=pow(57,after.count(0),MOD);value=[0]*5
                for start in range(5):
                    d=start;entry=[wt,0,0,0,0]
                    for x,y in zip(before,after):
                        d=(d+x-y)%5
                        local=b[d]
                        entry=[sum(z*local[(j-i)%5] for i,z in enumerate(entry))%MOD for j in range(5)]
                    assert d==start
                    value=[x+y for x,y in zip(value,entry)]
                row.append(sum((v%MOD)*RADIX**i for i,v in enumerate(value)))
            transfer.append(row)
        def multiply(a,b):
            cols=list(zip(*b))
            return [[packed(sum(x*y for x,y in zip(row,col))) for col in cols] for row in a]
        square=multiply(transfer,transfer)
        if width==2:power=square
        else:
            assert width==5
            power=multiply(multiply(square,square),transfer)
        total=packed(total+sum(row[i] for i,row in enumerate(power)))
        guard()
    return digits(total)


def small_all_links():
    width=2;n=width*width
    ans=[0]*5;values=list(product((-1,0,1),repeat=n))
    weights={a:pow(57,a.count(0),MOD) for a in values}
    for a,b in product(values,repeat=2):
        d=[x+y for x,y in zip(a,b)]
        for c in values:
            if any((d[j]-d[j^1]+c[j]-c[j^2])%5 for j in range(4)):continue
            h=sum(a)%5
            ans[h]=(ans[h]+weights[a]*weights[b]*weights[c])%MOD
    return tuple(ans)


def main():
    guard();dyadic();ternary();homology()
    assert small_all_links()==height_transfer(2)==current_transfer(2)==(1,59,8,8,59)
    assert current_transfer(5)==height_transfer(5)==(14,75,0,0,75)
    assert 4*75%125==50
    print('Native four-torus with orientation order 01,02,03,12,13,23.')
    print('Every dyadic side: shared/complementary two-plane numerators -348 / -698 on the retained stratum; difference 2 mod 4.')
    print('Every ternary-power side: relative-sign raw totals 1 / 7 and reference 4 mod 9; normalized difference 3 mod 9.')
    print('At side five: rank-four sectors divide into 625-element orbits; the specified rank-two sector is 50 mod 125.')
    print('Two currents/height transfers: (14,75,0,0,75) mod 125; full width-two link enumeration agrees.')


if __name__=='__main__':
    main()
