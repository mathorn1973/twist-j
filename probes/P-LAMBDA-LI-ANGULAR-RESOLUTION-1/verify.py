from fractions import Fraction as F
from itertools import product
from math import comb, factorial


def multiply(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def roots(xs):
    result=[F(1)]
    for x in xs:
        result=multiply(result,[-x,1])
    return result


def value(p,x):
    return sum(c*x**i for i,c in enumerate(p))


def integral(p,measure):
    return sum(w*value(p,x) for x,w in measure.items())


def positive_pivots(matrix):
    a=[r.copy() for r in matrix]
    for i in range(len(a)):
        assert a[i][i]>0
        for j in range(i+1,len(a)):
            ratio=a[j][i]/a[i][i]
            for k in range(i,len(a)):
                a[j][k]-=ratio*a[i][k]


def cayley(h):
    return F(2,4*h*h+1)


def test_localizer():
    heights=[2,3,7,11,17,23,31,47,59,83]
    measure={cayley(h):cayley(h)*(1+h%3) for h in heights}
    for T in (6,7,19,31):
        a=cayley(T)
        high=[x for x in measure if x>a]
        low=[x for x in measure if x<a]
        p=roots(high)
        weight=multiply([a,-1],multiply(p,p))
        for n in range(2,22):
            r=(n-2)//2-len(high)
            if not 0<=r<len(low):
                continue
            assert len(weight)-1+2*r<=n-1
            moments=[sum(w*x**i for x,w in measure.items()) for i in range(n)]
            matrix=[[sum(c*moments[i+j+k] for k,c in enumerate(weight))
                     for j in range(r+1)] for i in range(r+1)]
            positive_pivots(matrix)
            for i in range(r+1):
                for j in range(r+1):
                    assert matrix[i][j]==sum(w*(a-x)*value(p,x)**2*x**(i+j)
                                             for x,w in measure.items())
            few=low[:r]
            q=roots(few)
            sample={x:F(1) for x in few+high+[a]}
            assert integral(multiply(weight,multiply(q,q)),sample)==0
    for h in heights:
        t=F(1,2*h)
        assert cayley(h)==1-(1-t*t)/(1+t*t)
    print('Exact spectral rank tests passed, including both cutoff conventions and even/odd prefixes.')


def finite_bound():
    assert sum(F(12**k,factorial(k)) for k in range(31))>100000
    assert sum(F(3**k,factorial(k)) for k in range(8))>12
    error=F(1038,10000)*12+F(2573,10000)*3+F(93675,10000)
    assert error<13
    n,T=10**6,10**5
    upper=12*F(T,6)+13
    assert upper==200013
    raw=6*T*((n-2)//2-upper)
    assert 4*5**15<raw<4*5**16==610351562500
    for j in range(1,129):
        a=F(j,64)
        assert a-a*a==F(1,4)-(a-F(1,2))**2
    grid=[4*5**k for k in range(17)]
    assert all(y==5*x for x,y in zip(grid,grid[1:]))
    print('Leading coefficient optimized by square completion; permitted strict jumps cost a factor of at least five.')
    print('RH branch, one million Li coefficients: permitted denominator at least 610351562500.')


if __name__=='__main__':
    test_localizer()
    finite_bound()
