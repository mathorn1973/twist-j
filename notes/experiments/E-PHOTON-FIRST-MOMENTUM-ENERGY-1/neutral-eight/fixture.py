"""Integer zero-electric-sector transfer on the independent three-site pair of rings."""
from itertools import product
from collections import Counter
from fractions import Fraction


def exact(L=3,s=3):
    states=list(product((-1,0,1),repeat=L));W=Counter()
    for k in states:
        W[tuple((k[i-1]-k[i])%5 for i in range(L))]+=2**k.count(0)
    block=[a for a in states if sum(a)%5==0]
    K=[[2**b.count(0)*W[tuple((x-z)%5 for x,z in zip(a,b))] for b in block] for a in block]
    def mul(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
    M=[[int(i==j) for j in range(len(block))] for i in range(len(block))]
    for k in range(s):M=mul(M,K)
    z=sum(M[i][i] for i in range(len(M)))
    z2=sum(M[i][j]*M[j][i] for i in range(len(M)) for j in range(len(M)))
    return Fraction(z2,z*z)**2


if __name__=='__main__':print(exact(),float(exact()))
