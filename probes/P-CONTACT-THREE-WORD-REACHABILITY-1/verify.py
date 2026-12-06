"""Exact physical contact circuits in two independent integral representations."""
from collections import Counter, deque
from itertools import permutations, product

TRANSLATIONS = [(0,), (4,), (0, 1, 2, -1), (0, 2, 3, 1), (0, 1, 2, 1), (0, 4, 3, -1), (3, 5, 3, -1), (0, 1, 3, -1), (1, 7, 3, -1), (0, 7, 3, 1), (1, 2, 3, -1), (1, 4, 3, 1), (10, 11, 3, 1)]
ENDS = (6, 8, 9, 12)
PAIR_COUNT = 105
OUTPUT = (0, 168)
SCHEDULE = """
2 1 2  |  2 4 3  |  3 6 1  |  8 3 3  |  7 10 1  |  7 5 3
7 8 2  |  2 7 3  |  1 14 2  |  16 9 2  |  18 16 2  |  1 18 2
11 9 2  |  11 1 2  |  12 11 1  |  2 12 1  |  15 20 2  |  15 13 3
17 24 2  |  22 17 3  |  22 15 3  |  21 26 2  |  19 21 2  |  26 23 2
26 19 2  |  28 24 2  |  28 26 4  |  20 25 4  |  29 30 2  |  27 29 4
27 20 3  |  28 27 2  |  28 22 2  |  28 2 2  |  31 1 1  |  33 32 1
33 34 1  |  33 31 4  |  37 36 4  |  39 37 4  |  41 38 4  |  41 40 4
42 38 4  |  41 42 4  |  39 41 4  |  35 39 3  |  33 35 4  |  41 43 3
30 45 4  |  46 47 2  |  44 46 4  |  30 44 3  |  30 41 2  |  47 48 2
49 50 2  |  51 49 2  |  51 47 2  |  30 51 2  |  30 33 3  |  28 30 3
53 52 2  |  54 55 3  |  54 53 1  |  57 55 3  |  59 58 3  |  59 56 3
57 59 3  |  61 60 2  |  62 61 3  |  63 64 2  |  63 65 3  |  63 62 2
66 64 2  |  60 67 2  |  69 68 2  |  71 69 2  |  60 71 2  |  66 60 4
68 73 4  |  77 70 2  |  75 77 4  |  75 68 3  |  66 75 2  |  66 63 2
57 66 4  |  54 57 1  |  83 72 3  |  81 83 3  |  85 76 3  |  85 74 3
78 76 3  |  85 78 3  |  81 85 3  |  79 81 1  |  54 79 3  |  32 87 1
89 80 1  |  91 89 1  |  91 32 2  |  93 82 1  |  95 93 1  |  95 91 4
84 82 1  |  80 97 1  |  84 80 1  |  84 95 1  |  99 86 1  |  101 99 1
103 88 1  |  103 90 1  |  101 103 1  |  88 105 1  |  32 88 4  |  32 101 1
32 84 4  |  107 72 4  |  58 92 4  |  58 107 3  |  94 70 2  |  58 94 2
52 96 3  |  52 58 1  |  52 32 2  |  54 52 3  |  54 28 2  |  73 46 4
98 86 1  |  73 98 4  |  109 102 3  |  109 100 4  |  109 92 4  |  73 109 4
113 104 1  |  111 113 1  |  104 115 1  |  104 111 1  |  73 104 1  |  36 117 4
119 85 4  |  119 36 1  |  119 73 3  |  123 106 1  |  121 123 1  |  125 110 1
125 108 1  |  125 121 4  |  127 112 4  |  127 114 4  |  131 116 4  |  129 131 4
129 127 4  |  133 120 1  |  133 118 1  |  137 122 1  |  135 137 1  |  135 133 1
139 124 4  |  139 126 4  |  143 128 3  |  141 143 4  |  72 141 4  |  72 139 4
135 72 4  |  135 129 4  |  135 125 1  |  135 119 4  |  122 145 1  |  147 130 1
149 147 1  |  122 149 1  |  132 130 1  |  132 122 1  |  153 134 2  |  153 151 3
155 136 2  |  138 155 3  |  138 153 3  |  157 136 3  |  138 157 3  |  138 132 3
159 142 2  |  140 159 3  |  163 144 2  |  163 161 3  |  140 163 3  |  140 138 3
165 122 4  |  143 165 4  |  167 146 4  |  167 148 4  |  150 146 4  |  150 167 1
143 150 2  |  152 144 2  |  154 120 1  |  157 156 1  |  157 154 1  |  142 158 4
169 160 2  |  162 169 4  |  162 142 1  |  171 166 4  |  171 164 4  |  175 168 3
173 175 4  |  122 173 4  |  122 171 4  |  122 162 4  |  170 166 4  |  177 172 4
177 174 4  |  170 177 1  |  122 170 4  |  157 122 2  |  152 157 3  |  143 152 2
143 140 1  |  135 143 4  |  0 135 3  |  0 54 1  |  172 179 4  |  181 152 4
183 181 4  |  172 183 4  |  185 176 2  |  178 185 4  |  176 180 4  |  178 176 1
187 182 4  |  187 184 4  |  168 189 4  |  191 143 4  |  168 191 4  |  168 187 4
168 178 4  |  168 172 1  |  195 186 2  |  193 195 2  |  197 188 2  |  197 190 2
193 197 2  |  199 194 2  |  192 199 4  |  192 77 3  |  201 194 3  |  201 192 2
193 201 3  |  196 188 2  |  186 203 2  |  196 186 2  |  207 198 2  |  207 205 3
198 209 4  |  198 180 3  |  198 207 2  |  198 196 3  |  198 193 2  |  168 198 1
"""


def integer(n):
    return (n, 0, 0, 0)


def plus(a, b, sign=1):
    return tuple(x + sign*y for x,y in zip(a,b))


def rotate(a, k=1):
    for _ in range(k % 5):
        d = a[-1]
        a = (-d, a[0]-d, a[1]-d, a[2]-d)
    return a


def contact(a, b, k=1, require=False):
    for _ in range(k):
        difference = plus(a,b,-1)
        if any(x % 2 for x in difference):
            assert not require
            continue
        half = tuple(x//2 for x in difference)
        center = plus(b,half)
        delta = rotate(half)
        a,b = plus(center,delta),plus(center,delta,-1)
    return a,b


def five(a):
    # Fourier trace coordinates of the word in the generator j, where rho=j^2.
    coeff = [0]*5
    for i,x in enumerate(a):
        coeff[(2*i)%5] = x
    total = sum(coeff)
    return tuple(5*x-total for x in coeff)


def step_five(a,b):
    # Native incremental contact. Store five traces of sum zero, with
    # rotation an actual permutation and integrality checked separately.
    d = [x-y for x,y in zip(a,b)]
    if any(x%2 for x in d):
        return a,b,False
    movement = [(d[(i-2)%5]-d[i])//2 for i in range(5)]
    return plus(a,movement),plus(b,movement,-1),True


def full_energy(words):
    return tuple(sum(sum(v*w[(i+j)%5] for i,v in enumerate(w))
                     for w in words) for j in range(5))


def translation_test():
    zero = integer(0)
    shifts = []
    for k in range(1,5):
        s = plus(integer(1),rotate(integer(1),k),-1)
        shifts.append(s)
        nodes = []
        for record in TRANSLATIONS:
            if len(record)==1:
                nodes.append(integer(record[0]))
            else:
                i,j,h,sign = record
                l,r = contact(nodes[i],nodes[j],(k*h)%5,True)
                nodes.append(l if sign==1 else r)
        want = [plus(integer(v),s,sign) for sign in (-1,1) for v in (0,4)]
        assert [nodes[i] for i in ENDS]==want
    det = sum((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
              * product_values(shifts[i][p[i]] for i in range(4)) for p in permutations(range(4)))
    assert abs(det)==5
    # Unit inverse of J and an actual native 2-adic descent at large depth.
    inverse = plus(zero,plus(rotate(integer(1)),rotate(integer(1),3)),-1)
    assert plus(inverse,rotate(inverse))==integer(1)
    for h in (2,4,8,16,64,256):
        for z in [integer(1), (2,-1,3,4), (-3,1,-1,2)]:
            pz = plus(z,rotate(z),-1)
            y = tuple(-h*(a+b) for a,b in zip(rotate(pz),rotate(pz,3)))
            assert contact(zero,y,1,True)[1]==tuple((h//2)*x for x in pz)
    print('Four native translation templates in four embeddings; index five and exact dyadic descent.')


def product_values(items):
    result = 1
    for x in items: result *= x
    return result


def finite_shell_test():
    # Physical labelled inputs. Enumerate the complete semigroup orbit.
    zero,two = integer(0),integer(2)
    start=(zero,zero,two,two)
    seen={start}
    pending=deque([start])
    while pending:
        state=pending.popleft()
        for i in range(len(state)):
            for j in range(i+1,len(state)):
                s=list(state);s[i],s[j]=contact(s[i],s[j])
                t=tuple(s)
                if t not in seen:
                    seen.add(t);pending.append(t)
    pred=set()
    for a,b in product(range(5),repeat=2):
        minus=[plus(integer(1),rotate(integer(1),k),-1) for k in (a,b)]
        positive=[plus(integer(1),rotate(integer(1),k)) for k in (a,b)]
        for p in permutations(positive): pred.add(tuple(minus)+p)
    assert seen==pred
    for origin in [integer(0),(1,2,3,-4)]:
        for unit in [integer(1),(1,1,0,0),integer(-3)]:
            assert contact(origin,plus(origin,unit))==(origin,plus(origin,unit))
    print(f'Complete labelled two-plus/two-minus orbit: {len(seen)} states; odd-difference refusals.')


def physical_program():
    fields = [integer(0)] + [integer(x) for _ in range(PAIR_COUNT) for x in (6,2)]
    traces = list(map(five,fields))
    start_traces = list(traces)
    tally = Counter(sum(w)%5 for w in fields)
    gates = 0
    for line in SCHEDULE.splitlines():
        for item in line.split('|'):
            if not item.strip(): continue
            l,r,k = map(int,item.split())
            assert 0<=l<len(fields) and 0<=r<len(fields) and l!=r and 1<=k<=4
            for _ in range(k):
                fields[l],fields[r] = contact(fields[l],fields[r],require=True)
                traces[l],traces[r],accepted = step_five(traces[l],traces[r])
                assert accepted and traces[l]==five(fields[l]) and traces[r]==five(fields[r])
                gates += 1
    assert [fields[i] for i in OUTPUT]==[integer(20),integer(12)]
    assert tally==Counter(sum(w)%5 for w in fields)
    assert [sum(t) for t in zip(*traces)]==[sum(t) for t in zip(*start_traces)]
    assert full_energy(traces)==full_energy(start_traces)
    print(f'{PAIR_COUNT} literal pairs (6,2), one blank, {gates} accepted contacts: retained outputs 20 and 12.')


def shifted_bound():
    # Twice the cost Q for the minima at source residue r is r(5-r)/2.
    cost=[0,2,3,3,2]
    for m,z in product(range(1,67),range(1,52)):
        for t in (1,2,4):
            remaining = 2*(m*((6-t)**2+(2-t)**2)+z*t*t-(20-t)**2-(12-t)**2)
            minimum = m*cost[(1-t)%5]+(m-1)*cost[(2-t)%5]+(z-1)*cost[-t%5]
            expect = {1:50*m-960,2:5*(6*m+z-169),4:5*(2*m+6*z-127)}
            assert remaining-minimum==expect[t]
    # Enumerate 3^5 coefficient presentations as a small independent trace-norm control.
    for r in range(5):
        exact=min((5*sum(x*x for x in v)-sum(v)**2)//2
                  for v in product(range(3),repeat=5) if sum(v)%5==r)
        assert exact==cost[r]
    print('Three shifted energy accounts; one supplied zero requires at least 61 pairs for the two outputs.')


if __name__=='__main__':
    translation_test()
    finite_shell_test()
    physical_program()
    shifted_bound()
