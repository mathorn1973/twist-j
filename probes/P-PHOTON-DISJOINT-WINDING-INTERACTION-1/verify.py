"""Native incidence and independent small-area enumerations on rectangles."""
from collections import Counter
from itertools import combinations, product
import resource
import sys


class Torus:
    def __init__(self, width, height):
        self.area = width * height
        self.edges = []
        self.squares = []
        site = lambda x, y: (x % width) + width * (y % height)
        for y in range(height):
            for x in range(width):
                v = site(x, y)
                east = site(x + 1, y)
                north = site(x, y + 1)
                self.edges.extend([(v, east), (v, north)])
                self.squares.append(((2*v, 1), (2*east+1, 1),
                                     (2*north, -1), (2*v+1, -1)))

    def cuts(self):
        """All signed binary plaquette fillings paired with their complement."""
        out = Counter()
        for mask in range(1, (1 << self.area) - 1):
            boundary = [0] * len(self.edges)
            for i, face in enumerate(self.squares):
                if mask & (1 << i):
                    for edge, value in face:
                        boundary[edge] += value
            if sum(abs(v) for v in boundary) <= 6:
                for sign in (-1, 1):
                    out[tuple(sign*v for v in boundary)] += 1
        return out

    def routes(self):
        """Every signed field of up to three edges carrying one specified dipole."""
        left, right = self.edges[0]
        expected = [0] * self.area
        expected[left], expected[right] = 1, 4
        found = []
        for size in (1, 2, 3):
            for ids in combinations(range(len(self.edges)), size):
                for signs in product((-1, 1), repeat=size):
                    boundary = [0] * self.area
                    for i, val in zip(ids, signs):
                        s, t = self.edges[i]
                        boundary[s] -= val
                        boundary[t] += val
                    if [v % 5 for v in boundary] == expected:
                        found.append(tuple(zip(ids, signs)))
        return found


def histogram(hdim, vdim):
    horiz, vert = Torus(*hdim), Torus(*vdim)
    horizontal, vertical = horiz.cuts(), vert.cuts()
    routes = vert.routes()
    a, b = horiz.edges[0]
    answer = Counter()
    orientation = Counter()
    for u, ways in horizontal.items():
        occupied = [(i, v) for i, v in enumerate(u) if v]
        assert len(occupied) >= 4
        entries = []

        def append_row(position):
            if position < len(occupied):
                edge, sign = occupied[position]
                for row in routes:
                    if len(entries) + len(row) + len(occupied)-position-1 > 6:
                        continue
                    entries.extend((edge, f, s*sign) for f, s in row)
                    append_row(position+1)
                    del entries[-len(row):]
                return
            boundary = [[0]*len(vert.edges) for _ in range(horiz.area)]
            for e, f, s in entries:
                x, y = horiz.edges[e]
                boundary[x][f] += s
                boundary[y][f] -= s
            if any(v % 5 for x,row in enumerate(boundary) if x not in (a,b) for v in row):
                return
            assert all((x+y)%5 == 0 for x,y in zip(boundary[a],boundary[b]))
            z = tuple((v+2)%5-2 for v in boundary[a])
            count = ways * vertical[z]
            if count:
                answer[len(entries)] += count
                bins = [0]*4
                for e,f,s in entries:
                    bins[2*(e%2)+(f%2)] += abs(s)
                orientation[tuple(bins)] += count

        append_row(0)
    assert answer == {6:32}, (hdim,vdim,answer)
    assert orientation == {(2,2,2,0):32}
    return (2*horiz.area)*(2*vert.area)*answer[6]


def cube_overlap():
    # Fix a mixed face of orientation 02 at the origin. Enumerate adjacent
    # 3-cells, which flat face is lifted, and the signs of both pure sheets.
    def walls(axes, anchor, pure, sign, side):
        out = {}
        for i, excluded in enumerate(axes):
            plane = tuple(a for a in axes if a != excluded)
            for end in (0,1):
                x = list(anchor)
                x[excluded] += end
                out[plane,tuple(x)] = (-1)**i*(2*end-1)
        chosen = list(anchor)
        normal = next(a for a in axes if a not in pure)
        chosen[normal] += side
        factor = -sign*out[pure,tuple(chosen)]
        return {k:v*factor for k,v in out.items()}

    outcomes = set()
    fields = set()
    for p,q,r,s,sh,sv in product((0,1),(0,1),(0,1),(0,1),(-1,1),(-1,1)):
        h = walls((0,1,2),(0,-p,0,0),(0,1),sh,r)
        v = walls((0,2,3),(0,0,0,-q),(2,3),sv,s)
        joint = set(h)&set(v)
        if len(joint)!=1:
            raise AssertionError(joint)
        cross = next(iter(joint))
        if h[cross]+v[cross]:
            continue
        combined = {k:h.get(k,0)+v.get(k,0) for k in set(h)|set(v)}
        mixed = [k for k,c in combined.items() if c and k[0] not in ((0,1),(2,3))]
        assert len(mixed)==6
        shape = tuple(sorted((k,c) for k,c in combined.items() if c))
        outcomes.add(shape)
        fields.add((shape, sh, sv, r, s))
    # Distinct base sheets can give opposite choices of lift on a common cube
    # with the same signed boundary. Store the pure background choices as well
    # in the independent count below.
    assert len(fields)==32 and len(outcomes)==8
    return len(outcomes)


def main():
    totals = []
    for h,v in [((3,3),(3,3)), ((3,4),(3,3)), ((3,4),(4,3))]:
        totals.append(histogram(h,v))
        rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        assert rss*(1 if sys.platform=="darwin" else 1024)<256*1024**2
    assert totals==[10368,13824,18432]
    print("Native square incidences: complete signed binary fibres at horizontal and vertical active endpoints.")
    print("All mixed routes through surplus six: 0 below six; 32 fields per translated pair of adjacent endpoint edges.")
    print("Disjoint winding covariance counts on 3x3x3x3, 3x4x3x3, 3x4x4x3:",*totals)
    assert cube_overlap()==8
    print("Eight signed cube necks per anchored mixed face, four background choices; directional mixed powers 2,2,2,0.")


if __name__=="__main__":
    main()
