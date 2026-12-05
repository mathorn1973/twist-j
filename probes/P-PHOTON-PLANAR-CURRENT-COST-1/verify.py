"""Exact planar current tests, including a full finite-slab optimisation."""

from collections import Counter
from itertools import product
import os
import resource
import sys


STEPS = ((1,0), (-1,0), (0,1), (0,-1))


def require(value, message):
    if not value:
        raise AssertionError(message)


def guard():
    size = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != 'darwin':
        size *= 1024
    if size > 256 * 1024**2:
        os._exit(137)


def around(cell):
    x, y = cell
    return [(x+dx,y+dy) for dx,dy in STEPS]


def pieces(cells):
    left = set(cells)
    groups = []
    while left:
        seed = left.pop()
        stack = [seed]
        block = {seed}
        while stack:
            neighbours = left.intersection(around(stack.pop()))
            left.difference_update(neighbours)
            stack.extend(neighbours)
            block.update(neighbours)
        groups.append(frozenset(block))
    return groups


def perimeter(shape):
    return sum(other not in shape for cell in shape for other in around(cell))


def inner_edges(group):
    return sum(other in group for cell in group for other in around(cell)) // 2


def holes(shape):
    margin = {(x,y) for x in range(min(c[0] for c in shape)-1,max(c[0] for c in shape)+2)
              for y in range(min(c[1] for c in shape)-1,max(c[1] for c in shape)+2)}
    corner = min(margin)
    return [s for s in pieces(margin-shape) if corner not in s]


def trees(shape):
    return [s for s in holes(shape) if inner_edges(s) == len(s)-1]


def closed_cost(shape, charge):
    return charge*len(shape) + (charge-1)*perimeter(shape) - 2*len(trees(shape))


def cube_bd(cell):
    anchor, axes = cell
    result = {}
    for i,axis in enumerate(axes):
        top = list(anchor)
        top[axis] += 1
        smaller = axes[:i]+axes[i+1:]
        result[(tuple(top),smaller)] = (-1)**i
        result[(anchor,smaller)] = -(-1)**i
    return result


def boundary(field):
    edges = Counter()
    for p,value in field.items():
        for edge,sgn in cube_bd(p).items():
            edges[edge] += sgn*value
    return {e:v for e,v in edges.items() if v}


def planar(shape, z=0, w=0):
    return {((x,y,z,w),(0,1)):1 for x,y in shape}


def cup(shape, axis, step):
    walls = Counter()
    for x,y in shape:
        anchor = [x,y,0,0]
        anchor[axis] += min(0,step)
        base = ((x,y,0,0),(0,1))
        faces = cube_bd((tuple(anchor),(0,1,axis)))
        sgn_base = faces.pop(base)
        for p,v in faces.items():
            walls[p] -= sgn_base*v
    return {p:w for p,w in walls.items() if w}


def audit_native(shape, charge, extra=()):
    fill = set().union(*trees(shape), extra)
    field = Counter(planar(shape))
    field.subtract(planar(fill))
    dirs = [(3,-1),(2,1),(3,1),(2,-1)]
    for i,(axis,step) in enumerate(dirs[:charge-1]):
        field.update(cup(shape | fill if i == 0 else shape, axis, step))
    field = {p:v for p,v in field.items() if v}
    target = {e:charge*v for e,v in boundary(planar(shape)).items()}
    require(boundary(field) == target, 'entire signed current; every other edge zero')
    require(set(field.values()) <= {-1,1}, 'ternary native field')
    require(len(field) == closed_cost(shape, charge), 'native optimum witnesses')
    return frozenset(field.items())


def audit_masks():
    # All disjoint A,D patterns on a 3x3 cell box, with the infinite exterior vacant.
    box = [(x,y) for x in range(3) for y in range(3)]
    hole_info = {}
    count = 0
    for digits in product(range(3), repeat=9):
        shape = frozenset(box[i] for i,v in enumerate(digits) if v == 1)
        if not shape:
            continue
        d = frozenset(box[i] for i,v in enumerate(digits) if v == 2)
        if shape not in hole_info:
            hole_info[shape] = set(trees(shape))
        tau = hole_info[shape]
        h = sum(k in shape for c in d for k in around(c))
        f = sum(k not in shape and k not in d for c in d for k in around(c))
        lower_delta = 2*len(d) - h + f
        require(lower_delta >= -2*len(tau), 'native exterior lower bound')
        components = pieces(d)
        allowed = True
        for block in components:
            escape = sum(k not in shape and k not in d for c in block for k in around(c))
            excess = inner_edges(block) - len(block)
            allowed = allowed and ((escape == 1 and excess == -1)
                                   or (escape == 0 and excess in (-1,0)))
        equality = tau.issubset(components) and allowed
        require((lower_delta == -2*len(tau)) == equality, 'exhaustive equality-pattern test')
        count += 1
    return count


def triples(value):
    return [a for a in product((-1,0,1),repeat=3) if sum(a) == value]


def wall(pair, other):
    # In a three-horizontal-level slab the two transverse walls above each planar edge
    # are forced independently by its bottom/top horizontal coefficient differences.
    a,b = abs(pair[0]-other[0]), abs(pair[1]-other[1])
    return a+b if a <= 1 and b <= 1 else None


def row_options(inputs, charge):
    result = []
    zero = (0,0)
    for columns in product(*[triples(charge if is_in else 0) for is_in in inputs]):
        rails = tuple((lower,upper) for lower,_,upper in columns)
        sides = [wall(a,b) for a,b in zip((zero,)+rails,rails+(zero,))]
        if None not in sides:
            cost = sum(sum(abs(n) for n in col) for col in columns) + sum(sides)
            result.append((rails, cost))
    return result


def slice_solver(shape, width, length, charge):
    # Min-plus dynamic program plus exact number of all minimizing native slab fields.
    empty = ((0,0),)*width
    current = {empty:(0,1)}
    for y in range(length+1):
        opts = (row_options([(x,y) in shape for x in range(width)], charge)
                if y < length else [(empty,0)])
        nxt = {}
        for new, row_cost in opts:
            best, ways = None, 0
            for old,(prior,number) in current.items():
                cuts = [wall(a,b) for a,b in zip(old,new)]
                if None in cuts:
                    continue
                score = prior + row_cost + sum(cuts)
                if best is None or score < best:
                    best, ways = score, number
                elif score == best:
                    ways += number
            if best is not None:
                nxt[new] = (best,ways)
        current = nxt
        guard()
    return current[empty]


def multiplicity_in_three_dimensions(shape, width, length, charge):
    inside = {(x,y) for x in range(width) for y in range(length)}
    outside = sorted(inside - shape)
    tau = set(trees(shape))
    number = 0
    # Connected A only. Choose the supported signed v-direction set and assign each
    # optional/required connected exterior component to one of these directions.
    for mask in range(1 << len(outside)):
        d = {v for i,v in enumerate(outside) if mask & (1 << i)}
        cs = pieces(d)
        if not tau.issubset(cs):
            continue
        for c in cs:
            escapes = sum(k not in shape and k not in d for w in c for k in around(w))
            e = inner_edges(c)
            if not ((e == len(c)-1 and escapes in (0,1)) or (e == len(c) and escapes == 0)):
                break
        else:
            number += (charge-1)**len(cs)
    return number * (2 if charge == 2 else 1)


def fixtures():
    cases = [('notch', ['###','#.#']), ('domino-hole',['###','#.#','#.#','###']),
             ('cyclic-hole',['####','#..#','#..#','####']), ('diagonal',['#.','.#'])]
    for name,rows in cases:
        width, length = len(rows[0]), len(rows)
        shape = {(x,y) for y,row in enumerate(rows) for x,letter in enumerate(row) if letter == '#'}
        for q in (2,3):
            opt, count = slice_solver(shape,width,length,q)
            require(opt == closed_cost(shape,q), 'exact slab optimisation versus source formula')
            if len(pieces(shape)) == 1:
                predicted = multiplicity_in_three_dimensions(shape,width,length,q)
                require(count == predicted, 'all native minimizers vs classification')
            print(f'G2 PASS {name} q={q} optimum={opt} slab_minimizers={count}')
        first = audit_native(shape,5)
        if name == 'notch':
            other = audit_native(shape,5,{(1,1)})
            require(first != other, 'distinct notch minimizers')
    mixed = {(x,y) for x in range(9) for y in range(5)} - {(1,1),(1,2),(4,1),(5,1),(4,2),(5,2)}
    require(sorted(inner_edges(h)-len(h) for h in holes(mixed)) == [-1,0], 'mixed hole types')
    return len(audit_native(mixed,5))


if __name__ == '__main__':
    print(f'G1 PASS {audit_masks()} disjoint planar/basal masks and all equality types')
    size = fixtures()
    print(f'G3 PASS native 4D signed boundaries, equal-cost notch fillings, mixed-hole optimum={size}')
    print('Finite controls audit the general proof for prescribed planar currents.')
