"""Exact native heterogeneous gauge-calibration and inverse histogram controls."""
from fractions import Fraction as Q
from collections import defaultdict
from itertools import combinations, product
from math import prod

def step(x,d,n,size):
    a=list(x);a[d]=(a[d]+n)%size[d]
    return tuple(a)

def face(x,i,j,size):
    return ((x,i),(step(x,i,1,size),j),(step(x,j,1,size),i),(x,j))

def incidence():
    size=(4,7,5,3); axes=range(4)
    sites=list(product(*(range(n) for n in size)))
    orient=list(combinations(axes,2))
    factors=defaultdict(set)
    for x in sites:
        for i,j in orient:
            for e in face(x,i,j,size):factors[e].add((x,i,j))
    coord=[]
    for n in size:
        count=(-n)%5
        increments=[2 if j<count else 1 for j in range(n)]
        assert sum(increments)%5==0
        coord.append([sum(increments[:j])%5 for j in range(n)])
    blocks=0
    for i,j in orient:
        used=[set() for _ in range(5)]
        for x in sites:
            a=factors[x,i];b=factors[x,j]
            assert a&b=={(x,i,j)} and len(a|b)==11
            color=sum((1 if k!=j else -1)*coord[k][x[k]] for k in axes)%5
            assert used[color].isdisjoint(a|b)
            used[color].update(a|b)
            blocks+=1
    return blocks

def convolution(v,w):
    return [sum(v[j]*w[(k-j)%5] for j in range(5)) for k in range(5)]

def marginals(weights):
    # Native outward fluxes on an embedded boundary of a spatial 3-cube.
    z=None; rows=[]
    for p,chosen in enumerate(weights):
        distribution=[1,0,0,0,0]
        for q,other in enumerate(weights):
            if p!=q:distribution=convolution(distribution,other)
        nums=[x*distribution[-j%5] for j,x in enumerate(chosen)]
        if z is not None:assert sum(nums)==z
        z=sum(nums)
        rows.append(tuple(Q(n,z) for n in nums))
    return z,rows

def primary_totals(weights):
    n=24
    counts=[[0]*5 for _ in range(6)]
    first=[0]*n
    second=[[0]*n for _ in range(n)]
    total=0
    for prefix in product(range(5),repeat=5):
        angles=(*prefix,-sum(prefix)%5)
        wt=prod(w[j] for w,j in zip(weights,angles))
        total+=wt
        features=[]
        for p,j in enumerate(angles):
            counts[p][j]+=wt
            if j:features.append((4*p+j-1,1))
            else:features.extend((4*p+k,-1) for k in range(4))
        for a,v in features:
            first[a]+=wt*v
            for b,t in features:second[a][b]+=wt*v*t
    return total,[tuple(Q(n,total) for n in row) for row in counts],first,second

def positive_minors(matrix):
    # Exact symmetric fraction-free elimination; every displayed pivot is a
    # leading principal determinant, with no row/column permutations needed.
    a=[list(v) for v in matrix]
    previous=1;pivots=[]
    for k in range(len(a)):
        pivot=a[k][k]
        assert pivot>0
        pivots.append(pivot)
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                numerator=a[i][j]*pivot-a[i][k]*a[k][j]
                value,rem=divmod(numerator,previous)
                assert rem==0
                a[i][j]=value
        previous=pivot
    return pivots

def covariance_fixture():
    h=[[11,14,8,12,10],[12,8,9,13,15],[9,14,13,10,11],
       [10,9,12,8,14],[13,11,10,15,8],[12,13,9,11,10]]
    z,rows,first,second=primary_totals(h)
    assert (z,rows)==marginals(h)
    r=min(Q(min(w),max(w)) for w in h)
    n,d=r.numerator,r.denominator
    matrix=[]
    for i in range(24):
        row=[]
        for j in range(24):
            covnum=z*second[i][j]-first[i]*first[j]
            haar=(int(i==j)+1) if i//4==j//4 else 0
            row.append(150*d**11*covnum-n**11*z*z*haar)
        matrix.append(row)
    pivots=positive_minors(matrix)
    return len(pivots),len(str(pivots[-1]))

def uniform_var(v):
    return Q(sum(j*j for j in v),5)-Q(sum(v),5)**2

def pressure_fixture():
    e=[[(j+p*j*j+p*p+2)%3 for j in range(5)] for p in range(6)]
    f=[[(2*j*j+(p+2)*j+p)%3 for j in range(5)] for p in range(6)]
    h=[[4**n for n in row] for row in e]
    g=[[4**n for n in row] for row in f]
    middle=[[2**(u+v) for u,v in zip(row,other)] for row,other in zip(e,f)]
    zh,mh=marginals(h);zg,mg=marginals(g);zm,_=marginals(middle)
    r=min(Q(min(w),max(w)) for w in h+g)
    delta=[[x-y for x,y in zip(row,other)] for row,other in zip(e,f)]
    norm=sum(uniform_var(v) for v in delta)
    dot=sum(j*(a-b) for row,rh,rg in zip(delta,mh,mg) for j,a,b in zip(row,rh,rg))
    affinity2=Q(zm*zm,zh*zg)
    assert 0<affinity2<1 and norm>0
    # ln 4 < 7/5. For x in (0,1), -ln(sqrt(x)) >= (1-x)/2.
    assert sum(Q(7,5)**n/prod(range(1,n+1)) for n in range(7))>4
    assert (1-affinity2)/2 >= r**11/240*Q(7,5)**2*norm
    assert dot >= r**11/30*Q(7,5)*norm
    multiple=[(2,3,5,7,11,13)[i] for i in range(6)]
    scaled=[[v*t for v in row] for row,t in zip(h,multiple)]
    assert marginals(scaled)==(zh*prod(multiple),mh)
    return affinity2.numerator.bit_length(),affinity2.denominator.bit_length()

def inverse_solver(target):
    """Receives only the exact probabilities. Normalize each table at angle zero."""
    unit=10**9
    weights=[[unit]*5 for _ in range(6)]
    for _ in range(3):
        for p in range(6):
            _,ps=marginals(weights)
            new=[j*a/b for j,a,b in zip(weights[p],target[p],ps[p])]
            weights[p]=[int(unit*v/new[0]+Q(1,2)) for v in new]
            assert weights[p][0]==unit
    return weights

def sum_squares(table):
    return sum(j*j for row in table for j in row)

def inverse_fixture():
    h=[[37+((j+1)*(p+2)+(p-j)**2+2*j**3)%11 for j in range(5)] for p in range(6)]
    _,target,_,_=primary_totals(h)
    got=inverse_solver(target)
    _,fitted=marginals(got)
    r=min(Q(min(row),max(row)) for row in h+got)
    # ||5(Pf-P*)||²_Haar = 5 sum coordinate probability residuals squared.
    residual2=5*sum_squares([[j-k for j,k in zip(row,other)] for row,other in zip(fitted,target)])
    bound2=residual2*(30/r**11)**2
    assert 0<bound2<Q(1,10**6)
    # Independent direct upper bound on each true centered table discrepancy.
    # |log x - log y| <= |x-y|/min(x,y), and centering only reduces the norm.
    upper=[]
    for row,other in zip(h,got):
        a=[Q(j,row[0]) for j in row];b=[Q(j,other[0]) for j in other]
        upper.append([abs(j-k)/min(j,k) for j,k in zip(a,b)])
    actual_upper2=sum_squares(upper)/5
    assert actual_upper2<bound2
    return len(target)*4, bound2<Q(1,10**8)

if __name__=='__main__':
    print('G01 heterogeneous 4D plaquette blocks with true 30-color separation:',incidence())
    print('G02 positive native Fisher pivots and final determinant digits:',*covariance_fixture())
    print('G03 strict physical Hellinger ratio, numerator and denominator bits:',*pressure_fixture())
    print('G04 independent inverse coordinates and certified error below 1e-4:',*inverse_fixture())
