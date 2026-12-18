"""Exact and outward numerical checks including dark/bright multilevel cases."""
from fractions import Fraction as F
from itertools import product
from refine import M,improve,outside,population,visible,run


def purity(ts):return (1+sum(t*t for t in ts))/(1+sum(ts))**2
def major(a,h,d):return (1+M*a*a+d*h*h)/(1+M*a+d*h)**2

outside_tests=0
for t,a,h,d,rest in product((F(1,300),F(1,150)),(F(1,500),F(1,330)),
                            (F(1,1400),F(1,333),F(1,84)),(1,2,12,24),((),(F(1,3000),F(1,12000)))):
    ts=[t]*M+[h]*d+list(rest);p=purity(ts)
    assert p>F(1,2) and t>=a
    assert p<=major(a,h,d)
    if t==a and not rest:assert p==major(a,h,d)
    bounds=improve(float(p),float(a))
    assert max(ts)<=bounds['excited_single_cap']
    assert outside(float(p),population(float(p)),float(a),d)>=float(h)
    assert sum(ts)<=bounds['budget']
    assert float(max(ts)*(1+sum(ts))/(1+sum(x*x for x in ts)))<=bounds['gamma']
    if d>=12:assert min(t,h)<=bounds['second_star_cap']
    outside_tests+=1
# Saturation without other states and different orderings of dark/bright energies.
for a,h in ((F(1,400),F(1,200)),(F(1,220),F(1,450))):
    p=purity([a]*12+[h]*12)
    assert p==major(a,h,12)
    assert min(a,h)<=improve(float(p),float(a))['second_star_cap']
# Low purity: total mass only, and no observed initial level.
ts=[F(1,20)]*12+[F(1,100)]*80
p=purity(ts);assert p<F(1,2)
for witness in (0.,.025):
    q=improve(float(p),witness)
    assert float(sum(ts))<=q['budget'] and max(ts)<=q['excited_single_cap']
    assert q['gamma']>=float(max(ts)*(1+sum(ts))/(1+sum(x*x for x in ts)))
a,_,_=visible(.8,([0.]*5,[1.]*5,[1.]*5,[]),improve(.8,0.)['gamma'])
assert a==0 and not run({'ensemble':'center-neutral-heated-s8','target':'cube8','accepted':False},None,None)['qualified']
# An isolated first line at r=r1 and the other strength on r=r2 give equality
# for i=0. With further lines or upper support r1 replaced by a ceiling, the
# same ratio is still a rigorous lower weight.
for w,r1,r2,r3,i,j in product((F(1,4),F(3,5)),(F(3,5),F(7,10)),(F(2,5),),
                               (F(1,4),F(2,5)),range(4),range(1,5)):
    if j<=i:continue
    moment=lambda k:w*r1**k+(1-w)*r3**k
    low=(moment(j)-r2**(j-i)*moment(i))/(r1**i*(r1**(j-i)-r2**(j-i)))
    assert low<=w
    if r3==r2:assert low==w
print(f'PASS {outside_tests} single/doublet/other-star cases, exact saturation, low purity, missing witness and isolated residue')
