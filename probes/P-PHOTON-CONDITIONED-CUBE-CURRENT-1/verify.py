"""Exact native cube histories. All positive-axis cells keep their original labels."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


SIGN = (-1, 0, 1)
VERTICES = tuple(product((0, 1), repeat=3))


def moved(x, axis, delta=1):
    return tuple(v + (delta if i == axis else 0) for i, v in enumerate(x))


def parity(x):
    return (-1) ** (sum(x) % 2)


BONDS = [(x, i) for x in VERTICES for i in range(3) if x[i] == 0]
FACES = [(x, i, j) for x in VERTICES for i, j in combinations(range(3), 2)
         if x[i] == x[j] == 0]


def edge_orientations(x, i, j):
    return (((x, i), 1), ((moved(x, i), j), 1),
            ((moved(x, j), i), -1), ((x, j), -1))


def face_boundaries():
    result = {}
    for entries in product(SIGN, repeat=len(FACES)):
        boundary = Counter()
        for face, value in zip(FACES, entries):
            for bond, orientation in edge_orientations(*face):
                boundary[bond] += orientation * value
        key = tuple(boundary[b] for b in BONDS)
        result.setdefault(key, []).append(entries)
    return result


def internal_states():
    maps = [[(i, int(x == v) - int(moved(x, axis) == v))
             for i, (x, axis) in enumerate(BONDS) if x == v or moved(x, axis) == v]
            for v in VERTICES]
    accepted = {0: [], 5: []}
    for entries in product(SIGN, repeat=len(BONDS)):
        levels = []
        for v, row in zip(VERTICES, maps):
            level = 3 + parity(v) * sum(s * entries[i] for i, s in row)
            if level % 5:
                break
            levels.append(level)
        else:
            assert len(set(levels)) == 1
            accepted[levels[0]].append(entries)
    assert len(accepted[0]) == 1 and len(accepted[5]) == 9
    return accepted


def check_realizations(states, solutions):
    """Construct complete fields on small actual tori and check integer d*."""
    for dims in [(1, 4, 4, 4), (2, 4, 4, 4), (3, 4, 5, 6), (4, 5, 4, 4)]:
        period = dims[0]
        for mode, history in [(0, [states[0][0]] * period),
                              (5, [states[5][j % 9] for j in range(period)])]:
            cells = {}; shell = {}; target = Counter()

            def wrap(x):
                return tuple(v % d for v, d in zip(x, dims))

            def put(x, i, j, value, sealed=False):
                key = (wrap(x), i, j)
                assert key not in cells
                cells[key] = value
                if sealed:
                    shell[key] = value

            for t, bonds in enumerate(history):
                for (x, i), value in zip(BONDS, bonds):
                    put((t,) + x, 0, i + 1, value)
                diff = tuple(a - b for a, b in zip(bonds, history[t - 1]))
                for (x, i, j), value in zip(FACES, solutions[diff][0]):
                    put((t,) + x, i + 1, j + 1, value)
                for x in VERTICES:
                    target[(wrap((t,) + x), 0)] = mode * parity(x)
                    for i in range(3):
                        delta = 2 * x[i] - 1
                        ext = moved(x, i, delta)
                        start = x if delta > 0 else ext
                        put((t,) + start, 0, i + 1, parity(start), True)
                        axis = (i + 1) % 3
                        if ext[axis] == 0:
                            put((t,) + ext, 0, axis + 1, -parity(ext))
                for x, i in BONDS:
                    for axis in range(3):
                        if axis != i:
                            start = x if x[axis] else moved(x, axis, -1)
                            a, b = sorted((i + 1, axis + 1))
                            put((t,) + start, a, b, 0, True)
            assert len(shell) == 48 * period and sum(bool(v) for v in shell.values()) == 24 * period
            bd = Counter()
            for (x, i, j), value in cells.items():
                for (origin, axis), sign in edge_orientations(x, i, j):
                    bd[wrap(origin), axis] += sign * value
            assert {k: v for k, v in bd.items() if v} == {k: v for k, v in target.items() if v}
            assert sum(value != 0 for (_, i, _), value in cells.items() if i == 0) == (44 if mode else 48) * period
    print('G01 Native integer boundary, 48 shell labels, both complete histories: N=1,2,3,4 PASS')


def matrix_product(a, b):
    return [[sum(i * j for i, j in zip(row, col)) for col in zip(*b)] for row in a]


def polynomial_product(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def check_transfer(states, solutions):
    all_states = states[0] + states[5]
    reduced = Counter()
    for boundary, ways in solutions.items():
        reduced[tuple(x % 5 for x in boundary)] += sum(2 ** s.count(0) for s in ways)
    matrix = []
    for old in all_states:
        row = []
        for new in all_states:
            diff = tuple(a - b for a, b in zip(new, old))
            weight = reduced[tuple(x % 5 for x in diff)]
            assert weight == sum(2 ** s.count(0) for s in solutions.get(diff, []))
            row.append(weight)
        matrix.append(row)
    assert matrix == list(map(list, zip(*matrix)))
    assert matrix[0] == [66] + [0] * 9
    matrix = [row[1:] for row in matrix[1:]]
    assert min(min(row) for row in matrix) > 0
    traces = []; power = [[int(i == j) for j in range(9)] for i in range(9)]
    for _ in range(9):
        power = matrix_product(power, matrix)
        traces.append(sum(row[i] for i, row in enumerate(power)))
    poly = [1]
    for k in range(1, 10):
        a = -sum(poly[k-i] * traces[i-1] for i in range(1, k+1))
        assert a % k == 0
        poly.append(a // k)
    factors = [[1, -50]]*3 + [[1, -88, 1284]]*2 + [[1, -268, 3060]]
    predicted = [1]
    for fac in factors:
        predicted = polynomial_product(predicted, fac)
    assert poly == predicted
    ratios = [Fraction(16**n*traces[n-1], 16**n*traces[n-1] + 66**n) for n in range(1, 5)]
    assert ratios == [Fraction(144,145), Fraction(54016,54027), Fraction(1015386112,1015390105), Fraction(5958349815808,5958350211115)]
    print('G02 Native states 531441 and faces 729; exact neutral+charged blocks 1+9 PASS')
    print('G03 Exact conditional active probabilities N=1..4:', *ratios)
    return matrix


def check_single_readout(matrix, states):
    axial = [len({i for b, (_, i) in zip(state, BONDS) if not b}) == 1 for state in states]
    assert sum(axial) == 3
    for i, row in enumerate(matrix):
        assert [sum(x for x, a in zip(row, axial) if a == group) for group in (True,False)] == ([106,168] if axial[i] else [84,162])
    for edge in range(12):
        z = [3 * int(s[edge] == 0) - 1 for s in states]
        assert all(sum(v for v, a in zip(z, axial) if a == group) == 0 for group in (False,True))
        form = [0, 0, 0]
        for i, row in enumerate(matrix):
            for j, w in enumerate(row):
                form[int(not axial[i])+int(not axial[j])] += z[i]*z[j]*(w-50*(i == j))
        assert form == [-24, 216, -24]
    print('G04 All 12 individual face readers see eigenvalue 44+2*sqrt(163) PASS')


def source_filters():
    # Exact phase arithmetic: 10*w Fourier shift projector in Q[zeta].
    # Equality modulo Phi_5 is equivalent to equality up to one constant vector.
    assert 3**2 > 5  # Native minimum (3-sqrt(5))/4 is strictly positive.
    hats = {0: 2, 1: 1, -1: 1}
    for theta, h in product(range(5), SIGN):
        coeff = [0] * 5
        for k in range(5):
            for n, weight in hats.items():
                coeff[(n*(theta+k)-h*k) % 5] += weight
        coeff[(h*theta) % 5] -= 5*hats[h]
        assert len(set(coeff)) == 1
    print('G05 All 15 primary source filters in Q(zeta_5), denominator positive PASS')


if __name__ == '__main__':
    states = internal_states()
    solutions = face_boundaries()
    check_realizations(states, solutions)
    matrix = check_transfer(states, solutions)
    check_single_readout(matrix, states[5])
    source_filters()
