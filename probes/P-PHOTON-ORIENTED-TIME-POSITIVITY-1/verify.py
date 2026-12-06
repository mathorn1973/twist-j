"""Finite checks on spatial charge flows and standard oriented link reflection."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import prod


# Z[z]/(1+z+z^2+z^3+z^4), unnormalized integer Fourier coefficients.
def red(w):
    return tuple(w[j]-w[4] for j in range(4))

def plus(a,b): return tuple(x+y for x,y in zip(a,b))
def minus(a,b): return tuple(x-y for x,y in zip(a,b))
def scale(a,n): return tuple(x*n for x in a)
def mul(a,b):
    w=[0]*5
    for i,x in enumerate(a):
        for j,y in enumerate(b):w[(i+j)%5]+=x*y
    return red(w)
ZERO=(0,0,0,0)
ONE=(1,0,0,0)
Z=[red([int(j==i) for j in range(5)]) for i in range(5)]

def total(xs):
    out=ZERO
    for v in xs:out=plus(out,v)
    return out

def conj(a):
    return total(scale(Z[-i%5],v) for i,v in enumerate(a))

def psd(a):
    if a!=conj(a):return False
    # A real a in this basis is a0+a2(z²+z³)=a0−φ a2.
    u,v,w,s=a
    assert v==0 and w==s
    x,y=2*u-w,-w
    if x==0:return y>=0
    if y==0 or (x>0)==(y>0):return x>0
    if x>0:return x*x>=5*y*y
    return 5*y*y>=x*x

def transform(h):
    return [total(scale(Z[q*j%5],h[j]) for j in range(5)) for q in range(5)]

def step(x,d,n,sizes):
    v=list(x);v[d]=(v[d]+n)%sizes[d]
    return tuple(v)

def plaquette(base,i,j,size):
    return {(base,i):1,(step(base,i,1,size),j):1,
            (step(base,j,1,size),i):-1,(base,j):-1}

def path(base,segments,size):
    x=base;edges=Counter()
    for d,s in segments:
        y=step(x,d,s,size)
        key=(x if s>0 else y,d)
        edges[key]+=s;x=y
    return edges,x

def flow_controls():
    count=0
    for lengths in ((3,3,3),(3,4,5),(5,3,4)):
        for axis in range(3):
            others=[d for d in range(3) if d!=axis]
            anchors=[tuple(v-1 for v in lengths),(0,0,0)]
            for base in anchors:
                segments=[[(axis,1)]]+[
                    [(d,s),(axis,1),(d,-s)] for d in others for s in (1,-1)]
                flows=[path(base,g,lengths) for g in segments]
                assert all(t==step(base,axis,1,lengths) for _,t in flows)
                f=Counter()
                for branch,_ in flows:
                    assert f.keys().isdisjoint(branch)
                    f.update(branch)
                assert len(f)==13 and Counter(f.values())=={1:9,-1:4}
                for q in (1,2):
                    div=Counter()
                    for (x,d),v in f.items():
                        div[x]+=q*v;div[step(x,d,1,lengths)]-=q*v
                    assert sorted(n for n in div.values() if n)==[-5*q,5*q]
                    for d,m in enumerate(lengths):
                        assert all(sum(v*q for (x,k),v in f.items() if k==d and x[d]==s)%5==0
                                   for s in range(m))
                # A separate two-square flow agrees with itself at one edge.
                i,j=axis,others[0]
                lock=Counter(plaquette(base,i,j,lengths))
                lock.subtract(plaquette(step(base,i,-1,lengths),i,j,lengths))
                if -2 in lock.values():lock=Counter({e:-v for e,v in lock.items()})
                assert Counter(lock.values())=={2:1,1:2,-1:4}
                size=(4,*lengths)
                faces=[(x,i,j) for x in product(*(range(n) for n in size))
                       for i,j in combinations(range(4),2)]
                marks=[{((t,*x),d+1) for x,d in f} for t in (3,0)]
                shared={g for g in faces if all(v&plaquette(*g,size).keys() for v in marks)}
                assert len(shared)==13 and all(g[0][0]==3 and g[1]==0 for g in shared)
                collars=[{g for g in faces if g not in shared and v&plaquette(*g,size).keys()} for v in marks]
                assert collars[0].isdisjoint(collars[1])
                assert len(collars[0])==len(collars[1])<=65
                count+=1
    return count

def profile_controls():
    classes=Counter()
    detours=list(combinations_with_replacement(range(5),4))
    vectors=[(m,(-sum(m))%5) for m in product(range(5),repeat=4)]
    assert len(vectors)==625 and set(tuple(sorted(m)) for m,q in vectors)==set(detours)
    for h in product((1,2,4),repeat=5):
        z=transform(h)
        triple=[mul(z[q],mul(z[q],z[-q%5])) for q in range(5)]
        good=True
        for t in detours:
            v=z[-sum(t)%5]
            for q in t:v=mul(v,triple[q])
            good &= psd(v)
        shifts=[r for r in range(5) if all(psd(mul(z[q],Z[-q*r%5])) for q in range(5))]
        assert good==bool(shifts)
        if len(set(h))==1:assert len(shifts)==5
        else:assert len(shifts)<=1
        symmetric=h[1]==h[4] and h[2]==h[3]
        if symmetric:assert good==all(psd(x) for x in z)
        classes[symmetric,good]+=1
    assert len(classes)==4
    return sorted(classes.values())

def relative(h,signs,delta):
    return [prod(h[s*(x+d)%5] for s,d in zip(signs,delta)) for x in range(5)]

def conditional_controls():
    size=(4,3,4,3); center=(1,2,3,2); attached=(center,0)
    faces=[(x,0,i) for x in product(*(range(n) for n in size)) for i in range(1,4)]
    star=sorted(g for g in faces if attached in plaquette(*g,size))
    flow=[plaquette(*g,size) for g in star]
    signs=[v[attached] for v in flow]
    assert sorted(signs)==[-1]*3+[1]*3 and all(f[0][0]==1 for f in star)
    links={(x,k) for x in product(*(range(n) for n in size)) for k in range(4)}
    base={e:(sum((i+2)*v**2 for i,v in enumerate(e[0]))+e[1]+e[0][2]*e[1])%5 for e in links}
    def curl(v,U):return sum(n*U[e] for e,n in v.items())%5
    def reflection(U):
        new={}
        for (x,k),a in U.items():
            t,*y=x
            node=( ((-t) if k==0 else (1-t))%4,*y)
            new[node,k]=(-a if k==0 else a)%5
        return new
    rev=reflection(base)
    assert reflection(rev)==base
    for f in faces:
        x,k,d=f
        mirror=((-x[0]%4,*x[1:]),k,d)
        assert (curl(plaquette(*f,size),base)+curl(plaquette(*mirror,size),rev))%5==0
    # All five prescribed offsets are realized with actual neighboring time links.
    varying=next(i for i,s in enumerate(signs) if i and s==1)
    angle_rows=[]
    for a in range(5):
        delta=[a if k==varying else 0 for k in range(6)]
        U=dict(base);U[attached]=0
        used=set()
        for j,v in enumerate(flow):
            neighbor=next(e for e in v if e[1]==0 and e!=attached)
            assert neighbor not in used and all(neighbor not in v0 for k,v0 in enumerate(flow) if k!=j)
            used.add(neighbor)
            target=signs[j]*delta[j]
            U[neighbor]=(U[neighbor]+v[neighbor]*(target-curl(v,U)))%5
        row=[]
        for x in range(5):
            U[attached]=x
            angles=[curl(v,U) for v in flow]
            assert [(signs[j]*angles[j]-x)%5 for j in range(6)]==delta
            row.append(angles)
        angle_rows.append((delta,row))
    asymmetric=0
    for h in product((1,2,4),repeat=5):
        hr=tuple(h[-j%5] for j in range(5))
        separated=False
        for a,(delta,states) in enumerate(angle_rows):
            raw=[prod(h[j] for j in row) for row in states]
            reflected=[prod(hr[j] for j in row) for row in states]
            assert raw==relative(h,signs,delta) and reflected==relative(hr,signs,delta)
            zz=sum(raw);zr=sum(reflected)
            relative_indicator=[u*zr-v*zz for u,v in zip(raw,reflected)]
            different=raw[1]*reflected[0]!=reflected[1]*raw[0]
            # Exponentiated difference R(a+1)-R(a)-R(1)+R(0).
            predicted=h[(a+1)%5]*h[-a%5]*h[-1]!=h[-(a+1)%5]*h[a]*h[1]
            assert different==predicted and (not different or any(relative_indicator))
            separated|=different
        assert separated==(h!=hr)
        asymmetric+=separated
    assert asymmetric==216
    return asymmetric

def convolution(a,b):
    return [total(mul(a[i],b[(j-i)%5]) for i in range(5)) for j in range(5)]
def convolve_power(a,n):
    v=[ONE]+[ZERO]*4
    for _ in range(n):v=convolution(v,a)
    return v

def time_cycle():
    h0=[plus(scale(ONE,2),plus(Z[j],Z[-j%5])) for j in range(5)]
    def ring_end(h):
        # Independent orbit sums for actual link increments of the five spatial edges.
        k=[ZERO]*5
        for link in product(range(5),repeat=5):
            weight=ONE
            for j in link:weight=mul(weight,h[j])
            t=sum(link)%5
            k[t]=plus(k[t],weight)
        period=convolve_power(k,10)[0]
        previous=convolve_power(h,49)
        tagged=[mul(h[j],previous[-j%5]) for j in range(5)]
        assert total(tagged)==period
        return k,tagged,period
    base,tag,z=ring_end(h0)
    mean=total(mul(v,Z[j]) for j,v in enumerate(tag))
    assert psd(minus(scale(mean,2),z))
    assert psd(mean) and mean!=ZERO
    for r in (1,2,3,4):
        shifted,tags,zr=ring_end([h0[(j+r)%5] for j in range(5)])
        assert shifted==base and zr==z
        assert tags==[tag[(j+r)%5] for j in range(5)]
        mu=total(mul(v,Z[j]) for j,v in enumerate(tags))
        assert mu==mul(mean,Z[-r%5]) and mu!=conj(mu)
    return len(str(z[0]))

if __name__=='__main__':
    print('G01 actual seam and contractible-flow embeddings:',flow_controls())
    print('G02 finite five-angle profile class cardinalities:',profile_controls())
    print('G03 positive, gauge-invariant local reversal witnesses:',conditional_controls())
    print('G04 four matched boundary transfers, tagged 5 by 10 physical partition digits:',time_cycle())
