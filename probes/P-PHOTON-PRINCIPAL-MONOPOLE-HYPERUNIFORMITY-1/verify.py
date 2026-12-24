"""Exact primary checks for integer monopole hyperuniformity, Python standard library."""
from fractions import Fraction
from itertools import combinations, product


# Weights are scaled by four, giving entries in Z[sqrt(5)].
ZERO = (0, 0)
ONE = (1, 0)
WEIGHTS = ((8, 0), (3, 1), (3, -1), (3, -1), (3, 1))


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def mul(x, y):
    return x[0]*y[0] + 5*x[1]*y[1], x[0]*y[1] + x[1]*y[0]


def scaled(x, factor):
    return x[0]*factor, x[1]*factor


def positive(x):
    a, b = x
    if a >= 0 and b >= 0:
        return a+b > 0
    if a <= 0 and b <= 0:
        return False
    return a*a > 5*b*b if a > 0 else 5*b*b > a*a


def principal(n):
    return (n+2) % 5 - 2


def primary_trace():
    # On a transverse-unit reduction the unused link factors decouple from the
    # compact z-link clocks. Enumerate genuine periodic primary fields after
    # fixing one global shift. Every relative temporal winding is included.
    fingerprints=[]
    for width,length in ((3,3),(2,4)):
        states=list(product(range(5),repeat=width))
        rows=[]
        for x in states:
            spatial=[abs(principal(x[(i+1)%width]-x[i])) for i in range(width)]
            following=[]
            for y in states:
                electric=[principal(b-a) for a,b in zip(x,y)]
                bonds=spatial+[abs(f) for f in electric]
                if width==3:
                    re=2*electric[0]-electric[1]-electric[2]
                    im=electric[1]-electric[2]
                else:
                    re=electric[0]-electric[1]
                    im=0
                following.append((bonds.count(1),bonds.count(2),re,im))
            rows.append(following)
        grouped={}
        norm=0
        for first,state in enumerate(states):
            if state[0]!=0:
                continue
            for tail in product(range(len(states)),repeat=length-1):
                layers=(first,)+tail
                faces=[rows[u][layers[(d+1)%length]] for d,u in enumerate(layers)]
                key=(sum(term[0] for term in faces),sum(term[1] for term in faces))
                sums=grouped.setdefault(key,[0]*length)
                for d,term in enumerate(faces):
                    sums[d]+=faces[0][2]*term[2]+3*faces[0][3]*term[3]
                norm+=1
        assert norm==5**(width*length-1)
        moments=[ZERO]*length
        for (c1,c2),sums in grouped.items():
            weight=(8**(2*width*length-c1-c2),0)
            for cell,count in ((1,c1),(2,c2)):
                for _ in range(count):
                    weight=mul(weight,WEIGHTS[cell])
            for t,value in enumerate(sums):
                moments[t]=add(moments[t],scaled(weight,value))
        assert all(positive(scaled(v,-1)) for v in moments[1:])
        assert moments[1:]==list(reversed(moments[1:]))
        basis=(2,-1,-1) if length==3 else (2,0,-2,0)
        for q in range(length):
            twice_power=ZERO
            for t,value in enumerate(moments):
                twice_power=add(twice_power,scaled(value,basis[q*t%length]))
            assert positive(twice_power)
            assert positive(add(scaled(moments[0],4),scaled(twice_power,-1)))
        fingerprints.append(moments[1][0]%1000003)
    print('Exact primary mixed momenta: 390625 and 78125 periodic clock fields, crossed lags and powers',*fingerprints)


def native_box():
    # Independently enumerate the complete compact Z5 spin factor on a 2 x 3
    # cross-section; in the 2 x 3 x 1 x 1 torus its vortices are the 012 cube charges.
    coords = list(product(range(2), range(3)))
    def move(n, axis):
        a,b = coords[n]
        return coords.index(((a+(axis==0))%2,(b+(axis==1))%3))
    cuts = [{0},{0,1},{0,2,4},{0,1,3,5},set(range(6))]
    squares = [ZERO]*len(cuts)
    flux_squares = [ZERO]*len(cuts)
    z = ZERO
    for free in product(range(5),repeat=5):
        phi = (0,)+free
        sides = [[principal(phi[move(n,i)]-phi[n]) for i in range(2)] for n in range(6)]
        weight = ONE
        for pair in sides:
            for side in pair:
                weight = mul(weight,WEIGHTS[side%5])
        charge = []
        for n in range(6):
            curl = sides[n][0]+sides[move(n,0)][1]-sides[move(n,1)][0]-sides[n][1]
            assert curl%5==0
            charge.append(curl//5)
        assert sum(charge)==0
        z = add(z,weight)
        for n,cut in enumerate(cuts):
            # Boundary cochain directly as signed differences of adjacent cells.
            outgoing = sum((int(move(t,0) in cut)-int(t in cut))*sides[move(t,0)][1]
                           -(int(move(t,1) in cut)-int(t in cut))*sides[move(t,1)][0] for t in range(6))
            enclosed = sum(charge[t] for t in cut)
            assert outgoing==-5*enclosed
            squares[n] = add(squares[n],scaled(weight,enclosed**2))
            flux_squares[n] = add(flux_squares[n],scaled(weight,outgoing**2))
    assert all(positive(a) for a in squares[:-1]) and squares[-1]==ZERO
    assert flux_squares==[scaled(a,25) for a in squares]
    assert positive(z)
    print('Primary integer vortices: 3125 clock orbits, five regions, exact squared boundary flux',squares[3][0]%1000003)


def alternating_lines():
    tests = 0
    for length in range(3,10):
        for raw in range(1<<length):
            bits = [(raw>>i)&1 for i in range(length)]
            jump = [bits[(i+1)%length]-bits[i] for i in range(length)]
            lag = [sum(a*jump[(i+t)%length] for i,a in enumerate(jump)) for t in range(length)]
            for r in (Fraction(0),Fraction(3,11),Fraction(7,8),Fraction(1)):
                numerator = sum(lag[t]*(r**t+r**(length-t)) for t in range(length))
                assert 0 <= numerator <= lag[0]*(1+r**length)
                if r==1:
                    assert numerator==0
                tests+=1
    print('Periodic alternating-line inequalities, including both spectral endpoints',tests)


def full_four_dimensional_links():
    periods=(3,4,5,3)
    axes=range(4)
    def step(x,i):
        return tuple((v+(k==i))%p for k,(v,p) in enumerate(zip(x,periods)))
    points=list(product(*(range(n) for n in periods)))
    seed=4187
    links={}
    for x in points:
        for i in axes:
            seed=(16807*seed)%2147483647
            links[x,i]=seed%5
    faces={}
    for x in points:
        for i,j in combinations(axes,2):
            faces[x,i,j]=principal(links[x,i]+links[step(x,i),j]-links[step(x,j),i]-links[x,j])
    cubes={}
    for x in points:
        for i,j,k in combinations(axes,3):
            curl=(faces[step(x,i),j,k]-faces[x,j,k]-faces[step(x,j),i,k]
                  +faces[x,i,k]+faces[step(x,k),i,j]-faces[x,i,j])
            assert curl%5==0
            cubes[x,(i,j,k)]=curl//5
    for x in points:
        assert sum((-1)**i*(cubes[step(x,i),tuple(j for j in axes if i!=j)]
                              -cubes[x,tuple(j for j in axes if i!=j)]) for i in axes)==0
    counts=[sum(abs(v) for (x,dirs),v in cubes.items() if dirs==three) for three in combinations(axes,3)]
    assert min(counts)>0
    print('Full 3x4x5x3 primary-link fixture: four integer-current orientations, exact closure',*counts)


if __name__=='__main__':
    primary_trace()
    native_box()
    alternating_lines()
    full_four_dimensional_links()
