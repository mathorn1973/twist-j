"""Upper bound on the lowest positive transition in the previously studied torus traces."""
from math import asinh, expm1, log1p, nan, pi, sin
from statistics import mean
from historical import SIZES, load_blocks, standard_error


def invert(size, ratio):
    # R(x) = (1-h(x))/f(x); stable at x=0 and for small finite x.
    coeff = [(sin(pi/size)/sin(j*pi/size))**2 for j in range(1, size//2+1)]
    if not 1 < ratio <= sum(coeff):
        return nan
    def r(x):
        s = x*x
        return -expm1(-sum(log1p(c*s) for c in coeff))*(1+s)/s
    hi = 1.
    while r(hi) > ratio:
        hi *= 2.
    lo = 0.
    for _ in range(60):
        mid = (lo+hi)/2
        if r(mid)>ratio:
            lo = mid
        else:
            hi = mid
    return 2*asinh(hi*sin(pi/size))


if __name__ == '__main__':
    data = load_blocks()
    print('L\tcentral_edge_upper\tadverse_edge_upper')
    for size in SIZES:
        rows = [data[size, i] for i in range(4)]
        num = [[s0-size*cmid for s0,_,cmid in chain] for chain in rows]
        den = [[s1 for _,s1,_ in chain] for chain in rows]
        a, b = mean(map(mean,num)), mean(map(mean,den))
        central = invert(size,a/b)
        adverse = invert(size,(a-3*standard_error(num))/(b+3*standard_error(den)))
        print(f'{size}\t{central:.8f}\t{adverse:.8f}')
