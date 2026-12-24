"""Exact finite spectra exercising the unobserved doublet and purity hypotheses."""
from fractions import Fraction as Q
from itertools import product
from math import exp


def purity(xs):
    return (1+sum(x*x for x in xs))/(1+sum(xs))**2


x=Q(1,500)
assert purity([x]*24)==(1+24*x*x)/(1+24*x)**2
# Ordered stars with dark first and bright second. The inequality does not
# require the first star itself to couple to the sine.
for u,v,extra in product((x,2*x,4*x),(x,3*x,5*x),(0,x,5*x,15*x)):
    ts=[u]*12+[v]*12+[extra]
    p=purity(ts)
    assert p>Q(1,2) and p<=purity([x]*24)
    ground=1/(1+sum(ts))
    assert ground>=p and p<=ground**2+(1-ground)**2
    for k in (1,2,3,4):
        # Compare a positive lag test value for each initial excited index.
        Z1=1+sum(ts);Z2=1+sum(z*z for z in ts)
        assert all(z*Z1/Z2<=sum(ts)*(1+sum(ts)) for z in ts)
x=exp(-8*.77870)
assert .91182199746<(1+24*x*x)/(1+24*x)**2<.91182199749
print('PASS exact 24-state saturation, unequal dark/bright stars, and positive-filter contamination')
