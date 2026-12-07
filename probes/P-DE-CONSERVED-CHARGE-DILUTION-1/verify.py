"""Independent exact finite controls for the charge-dilution equation of state."""
from fractions import Fraction as Q
from itertools import combinations, product


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def convex_faces():
    """Test every pair of selected subgradients, including pressure jumps at corners."""
    checks = equalities = strict = 0
    for slopes in ((1, 2, 4, 5), (2, 5, 6, 9)):
        corners = (Q(1, 7), Q(3, 7), Q(5, 7))
        intercepts = [Q(19)]
        for left, right, x in zip(slopes, slopes[1:], corners):
            intercepts.append(intercepts[-1] + x * (left - right))
        points = []
        for s in sorted(set(corners) | {Q(i, 14) for i in range(1, 15)}):
            values = [b + m * s for m, b in zip(slopes, intercepts)]
            h = max(values)
            active = [Q(m) for m, value in zip(slopes, values) if value == h]
            selections = sorted(set(active + [(min(active) + max(active))/2]))
            points.append((s, h, selections))
        for (u, hu, lo), (v, hv, hi) in combinations(points, 2):
            for pu, pv in product(lo, hi):
                low_y = hu/(u*pu) - 1
                high_y = hv/(v*pv) - 1
                require(low_y > 0 and high_y > 0, 'negative pressure fixture')
                gap = u*low_y - v*high_y
                require(gap >= 0 and (gap == 0) == (pu == pv), 'expansion envelope')
                checks += 1
                equalities += gap == 0
                strict += gap > 0
    require(equalities and strict, 'linear and curved comparisons present')
    return checks, equalities, strict


def energy(x, y):
    kinetic = (3*x*x + 2*x*y + 2*y*y)/2
    return 17 + kinetic - ((x-y)**4 + (x+2*y)**4)/40000


def tangent_values(s, x, y):
    # Fourth-degree-exact centered derivative stencils applied to the energy itself.
    step = Q(1, 37)
    h = lambda k: energy((s+k*step)*x, (s+k*step)*y)
    first = (h(-2)-8*h(-1)+8*h(1)-h(2))/(12*step)
    second = (-h(-2)+16*h(-1)-30*h(0)+16*h(1)-h(2))/(12*step**2)
    return h(0), first, second


def two_charges():
    checks = 0
    charges = ((1, -2), (2, 1), (Q(1, 3), 1), (Q(-3, 2), 1), (0, 1))
    for x, y in charges:
        x, y = Q(x), Q(y)
        for s in (Q(1, 8), Q(1, 3), Q(3, 4), Q(1)):
            h, v, acc = tangent_values(s, x, y)
            # Independently differentiate the two nonaligned quartic energy terms in coordinates.
            u, w = s*x, s*y
            d, f = u-w, u+2*w
            grad = (3*u+w-(d**3+f**3)/10000, u+2*w+(d**3-2*f**3)/10000)
            hxx = 3-Q(3,10000)*(d*d+f*f)
            hxy = 1+Q(3,10000)*(d*d-2*f*f)
            hyy = 2-Q(3,10000)*(d*d+4*f*f)
            require(hxx>0 and hxx*hyy>hxy*hxy, 'convex Hessian')
            require(v==x*grad[0]+y*grad[1] and acc==x*x*hxx+2*x*y*hxy+y*y*hyy, 'charge-ray derivatives')
            pressure=s*v-h
            require(-1 < pressure/h < 0 and 0 < s*acc/v < 1, 'rolling negative-pressure states')
            w_now = pressure/h
            w_prime = -3*s*(s*acc*h-pressure*v)/h**2
            require(w_prime == 3*(1+w_now)*(w_now-s*acc/v), 'dilution dynamics')
            checks+=1
    return checks


def powers_and_exception():
    exponents = (Q(1, 15), Q(1, 3), Q(1), Q(7, 6), Q(3, 2), Q(2), Q(7, 3))
    for a in exponents:
        # h(s)=s^a, s=t^denominator; test exact secants against positive tangent density.
        t=Q(3, 4); s=t**a.denominator; h=t**a.numerator
        tangent=a*h/s
        above_tangent=1-h-(1-s)*tangent
        require((above_tangent>0)-(above_tangent<0)==(a>1)-(a<1), 'power-law secant')
        require((s*tangent-h)/h==a-1, 'constant equation of state')
    y0=Q(14); low=8*y0; high=64*(y0+Q(1,2))-Q(1,2)
    require(-low/(1+low)==-Q(112,113) and -high/(1+high)==-Q(1855,1857), 'doubling boundaries')
    for ell in (Q(1,5), Q(4,5), Q(3,2)):
        # Canonical scalar + exponential potential. Units M_Pl=1, t>0;
        # express exact coefficients of Ht, t^2 kinetic and t^2 V in ell=lambda^2.
        ht=2/ell; kinetic=2/ell; pot=2*(6-ell)/ell**2
        require(3*ht**2==kinetic+pot, 'Friedmann constraint')
        require(-2+6*ht-ell*pot==0, 'Klein-Gordon equation times lambda t squared')
        require((kinetic-pot)/(kinetic+pot)==-1+ell/3, 'potential exception')
    return len(exponents)


if __name__ == '__main__':
    count, linear, strict = convex_faces()
    print(f'G1 PASS {count} charge-ray secants, {linear} affine equalities, {strict} strict inequalities')
    print(f'G2 PASS {two_charges()} two-charge directional tests; positive Hessians and subluminal background derivatives')
    print(f'G3 PASS {powers_and_exception()} power exponents; exact doubling bounds and three potential controls')
    print('The proof classifies constant exponents on each convex charge ray. An independent native source remains required.')
