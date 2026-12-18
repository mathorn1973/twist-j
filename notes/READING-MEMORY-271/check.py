"""NON-CANONICAL. Exact checks for the reading and memory note. Python 3.10+."""
from itertools import permutations, product
from math import isqrt

def check(ok, *data):
    if not ok:
        raise ArithmeticError(data)

# Five coefficients modulo the common pentagon, with last coordinate zero.
def red(v):
    return tuple(x-v[4] for x in v)

def add(x, y, k=1):
    return red([a+k*b for a, b in zip(x, y)])

def mul(x, y):
    return red([sum(x[j]*y[(i-j) % 5] for j in range(5)) for i in range(5)])

def phase(k):
    return red([int(i == k % 5) for i in range(5)])

def bar(v):
    return v[:1]+v[:0:-1]

def det(x):
    cols = [mul(x, phase(k)) for k in range(4)]
    total = 0
    for p in permutations(range(4)):
        term = (-1)**sum(i > j for k, i in enumerate(p) for j in p[k+1:])
        for i, j in enumerate(p):
            term *= cols[i][j]
        total += term
    return total

def order(x):
    return next(n for n in range(1, 271) if pow(x, n, 271) == 1)

one, z, w, t = map(phase, range(4))
J = add(one, w)
B = add(w, t)
T = mul(mul(add(one,z,-1),add(one,w,-1)),add(one,phase(4),-1))
D = add(T,B,-1)
series = (0,)*5
for k in range(8):
    series = add(series,phase(k),(-1)**k.bit_count())
check(T == series)
check(D == add(add(tuple(4*x for x in one),J,-1),mul(J,J),-1))
check(mul(D,bar(D)) == add(tuple(16*x for x in one),B,-1))
cubic = add(add(one,z,-3),w,3)
check(mul(J,D) == mul(t,cubic))
check(det(D) == 271 and det(J) == 1)
check(all(271 % n for n in range(2,isqrt(271)+1)))
print("D, J, D*conjugate(D), cubic identity and both determinants OK")

def value(v, r):
    return sum(c*pow(r,k,271) for k,c in enumerate(v)) % 271

rows = []
for r in range(2,271):
    if pow(r,5,271) != 1:
        continue
    j = value(J,r)
    steps = order(j)
    observations = [int(i==1) for i in range(271)]
    classes = [0]*271
    for n in range(1,272):
        pairs = [(observations[i], classes[i*j % 271]) for i in range(271)]
        ids = {p:k for k,p in enumerate(sorted(set(pairs)))}
        classes = [ids[p] for p in pairs]
        check(len(ids) == 1+min(n,steps), r,n)
    rows.append((r,j,steps,value(D,r),len(ids)))
check(rows == [(10,101,270,0,271),(100,245,135,167,136),
               (187,11,135,143,136),(244,188,54,244,55)], rows)
check([pow(101,270//p,271) for p in (2,3,5)] == [270,28,187])
check((28**2+28+1) % 271 == 0 and (10*(1-28)) % 271 == 1)
print("root, J, order, D, stable classes:", rows)

# The four elements of order eight in the field of 25 elements.
def fm(x,y):
    a,b=x
    c,d=y
    return ((a*c+2*b*d)%5,(a*d+b*c)%5)

def fp(x,n):
    a=(1,0)
    for _ in range(n):
        a=fm(a,x)
    return a

images={(e,d):fm(((e*(1+2*d))%5,0),fp((0,1),7))
        for e,d in product((1,-1),repeat=2)}
check(set(images.values())=={x for x in product(range(5),repeat=2) if fp(x,4)==(4,0)})
for (e,d),x in images.items():
    check(fp(x,5)==images[-e,d] and fp(x,7)==images[e,-d])
print("Four signed diagonals and both involutions OK")

# Two fixed codes, one per parity of the tick. No choice of a hidden phase.
def survivors(last):
    alive=0
    for codes in product(permutations(range(4)),repeat=2):
        path=[codes[n%2][n.bit_count()%4] for n in range(last+1)]
        alive+=all((u-v)%4!=2 for u,v in zip(path,path[1:]))
    return alive

check((survivors(15),survivors(16))==(24,0))
print("576 code pairs, 24 through tick 15, none through 16")
# A freely chosen fixed binary observation, one per marked quotient.
reps = [1,3,5,7,9,11,13,15,27,19,17,21,23,31,29,
        25,47,39,35,43,41,45,37,51,53,55,61,57,59,63]

def circuit(group):
    edges = {}
    for x in group:
        for _ in range(9):
            edges.setdefault(x >> 1, []).append(x & 255)
            x = (x >> 1) | ((x & 1) << 8)
    stack = [group[0] >> 1]
    out = []
    while stack:
        v = stack[-1]
        if edges.get(v):
            stack.append(edges[v].pop())
        else:
            out.append(stack.pop())
    out.reverse()
    check(len(out) == 9*len(group)+1 and out[0] == out[-1])
    return [x >> 7 for x in out[:-1]]

for root,j,r,_,_ in rows:
    obs = {0:0}
    for start in range(1,271):
        if start in obs:
            continue
        pos = (len(obs)-1)//9
        x = start
        for bit in circuit(reps[pos:pos+r//9]):
            check(x not in obs)
            obs[x] = bit
            x = x*j % 271
        check(x == start)
    words = {tuple(obs[x*pow(j,n,271)%271] for n in range(9)) for x in range(271)}
    check(len(words) == 271)
    print("Nine samples:",root,len(words),"distinct records")
print("OK")
