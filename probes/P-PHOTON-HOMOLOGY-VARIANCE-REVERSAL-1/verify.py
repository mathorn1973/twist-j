"""Native closed ternary cells, their homologies, and two independent count polynomials."""
from fractions import Fraction as F
from itertools import product
from math import comb


def multiply(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c


def cube(a):
    return multiply(multiply(a,a),a)


def single_neutral(length):
    by_residue=[[int(k==0)] for k in range(5)]
    for _ in range(length):
        new=[[0]*(len(by_residue[0])+1) for k in range(5)]
        for k,current in enumerate(by_residue):
            for f,count in enumerate(current):
                new[k][f]+=count
                new[(k+1)%5][f+1]+=count
                new[(k-1)%5][f+1]+=count
        by_residue=new
    return by_residue[0]


def direct(length):
    # Three longitudinal fields must be constant. Enumerate all other faces,
    # including every face of the single-cell case, as separate native cells.
    counts=[0]*(6*length+1)
    neutral=counts.copy()
    for sheet in product((-1,0,1),repeat=3):
        for transverse in product((-1,0,1),repeat=3*length):
            occupied=length*sum(map(abs,sheet))+sum(map(abs,transverse))
            counts[occupied]+=1
            if all(v==0 for v in sheet) and all(sum(transverse[k::3])%5==0 for k in range(3)):
                neutral[occupied]+=1
    poly=cube(single_neutral(length))
    assert neutral==poly+[0]*(len(neutral)-len(poly))
    layer=[1]+[0]*(length-1)+[2]
    assert counts==multiply(cube(layer),[(2**j)*comb(3*length,j) for j in range(3*length+1)])


def native_contrast(length):
    neutral=single_neutral(length)
    # Independent direct combinatorial expansion at fixed number of occupied faces.
    for j,count in enumerate(neutral):
        assert count==comb(length,j)*sum(comb(j,k) for k in range(j+1) if (2*k-j)%5==0)
    moments=[sum(F(count*j**k,2**j) for j,count in enumerate(neutral)) for k in (0,1,2)]
    var=moments[2]/moments[0]-(moments[1]/moments[0])**2
    filled=F(2,2**length+2)
    return 3*(length**2*filled*(1-filled)+F(length,4)-var)


if __name__=='__main__':
    for length in (1,2,3):
        direct(length)
    print('All native closed fields and neutral-subensemble count polynomials matched at L=1,2,3.')
    for length in range(1,65):
        c=native_contrast(length)
        assert c>0 if length<=10 else c<0
    print('Born variance contrast positive through L=10; negative for L=11..64 by exact independent counts.')
    p=F(9,10)
    assert 1/(1+2*F(2,3)**16+2*F(1,10)**16)>p
    assert (p-F(1,16))*p*F(13,10)**16/16>1
    print('Uniform tail from L=16 passed the certified exponential comparison.')
    # A tent of slopes +L and -L attains the sharp integral inequality.
    for height in range(1,10):
        for join in range(1,12):
            t=F(join,12)
            left=height*(1-t)
            right=height*t
            peak=height
            mean=(t*(left+peak)+(1-t)*(right+peak))/2
            assert 4*(mean-(left+right)/2)==height-(right-left)**2/height
    print('Sharp two-endpoint slope control passed exact extremizing tent profiles.')
