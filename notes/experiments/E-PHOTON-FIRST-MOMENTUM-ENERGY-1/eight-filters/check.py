"""Finite exact audits of analytic cutoff filters and packing."""
from fractions import Fraction as F
from itertools import product
for a,h,x in product(map(F,('.8','.85','.90','.95')),map(F,('.33','.45','.48')),map(F,('0','.33','.45','.46','.50','1','2','12'))):
    for i,j in ((2,1),(3,1),(1,2),(2,2)):
        G=x**i*(x**j-h**j)
        if j==1:
            H=x**(i-1)*(x-a*h)**2/(4*a*(1-a))
            diff=x**(i-1)*((2*a-1)*x-a*h)**2/(4*a*(1-a))
        else:
            H=x**i*(x-a*h)**2/(1-a*a)
            diff=x**i*(a*x-h)**2/(1-a*a)
        assert H>=0 and H-G==diff>=0
r=list(map(F,('0','.20','.41','.45','.50')))
w=list(map(F,('.15','.05','.30','.24','.26')))
def moment(k):return sum(z*x**k for z,x in zip(w,r))
for s in (16,32):
    B=sum(x**s for x in r)
    for i,j in product(range(4),range(1,5)):
        if i<j:assert moment(j)**(s-i)<=moment(i)**(s-j)*moment(s)**(j-i)
    y=F('.48');q=sum(z*x*(x-y)**2 for z,x in zip(w,r))
    for h in map(F,('.20','.32','.43','.44')):
        leak=min(h**s,h**(s-1)*q/(y-h)**2)
        single=max(z for x,z in zip(r,w) if x>h)
        assert sum(z*x**s for x,z in zip(r,w) if x<=h)<=leak
        assert (moment(s)-leak)/B<=single
        assert sum(z for x,z in zip(r,w) if x>h)/(B//h**s)<=single
print('PASS exact positive majorants at forward/reverse ratios and exact finite-spectrum packing')
