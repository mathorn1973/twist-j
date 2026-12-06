"""Rational checks of symmetry, purity packing, and reported vacuum inequalities."""
import hashlib
from fractions import Fraction as Q
from itertools import product, permutations
import json
from pathlib import Path
import sys


def read(path, digest):
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == digest
    return json.loads(data, parse_float=Q)


def exp_minus(x):
    # The signed Taylor remainder of exp(-x), x>=0, brackets the result.
    x = Q(x)
    assert 0 <= x <= 24
    v = t = Q(1)
    for i in range(1, 101):
        t *= -x / i
        v += t
    return v - t*x/101, v


def synthetic():
    # Six distinct signed wave vectors and two transverse orientation labels.
    hit = {(s[0], p[0], p[1]) for s in product((-1, 1), repeat=3)
           for p in permutations(range(3))}
    assert len(hit) == 12
    for mult in (2, 6, 12):
        for i, j in product(range(1, 8), repeat=2):
            t = [Q(i, 1000), Q(j, 1000)]
            for other in ([], [Q(1, 50)], [Q(1, 30), Q(1, 9)]):
                total = sum(t)
                rest = sum(other)
                assert mult*total+rest < 1
                true = (1+mult*sum(x*x for x in t)+sum(x*x for x in other))/(1+mult*total+rest)**2
                assert true <= (1+mult*total**2)/(1+mult*total)**2
                low = min(t)
                assert true <= (1+2*mult*low**2)/(1+2*mult*low)**2
        v = Q(1, 100)
        p = [Q(1)] + [v]*mult
        assert sum(x*x for x in p)/sum(p)**2 == (1+mult*v*v)/(1+mult*v)**2


def sixth_root_upper(value):
    # Bisection in integer millionths with an exact upper endpoint.
    scale = 10**6
    lo, hi = 0, scale
    target = value * scale**6
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**6 >= target:
            hi = mid
        else:
            lo = mid
    return Q(hi, scale)


def purity_curve(m, t):
    return (1+m*t*t)/(1+m*t)**2


def check(inputs, historical):
    p = Q("0.77286911164882")
    assert historical["purity_lower"] == inputs["neutral_purity_lower"] >= p > Q(1,2)
    assert inputs['calibrated_purity'] and inputs['source_sha256']['vacuum_moment_report'] == HISTORY_SHA
    rows = historical['true_magnetic_vacuum_T36_T72']['rows']
    mode2 = next(x for x in rows if x['mode'] == 2 and x['sensor'] == 'sin')
    second = Q('.20298263')
    assert mode2['mean_r'][0] >= second
    budget12 = Q('.011532996')
    assert purity_curve(12, budget12) < p
    assert purity_curve(12, exp_minus(6*Q('.74375719'))[0]) < p
    budget = Q('.011463052')
    assert budget12 - second**6 < budget
    assert purity_curve(48, exp_minus(6*Q('.97563048'))[0]) < p

    u = [x+3*e for x,e in inputs['lag_pairs_T72']]
    gap, gamma = inputs['neutral_gap_lower'], inputs['excited_comparison_factor']
    l = [x-3*e-gamma*(a+3*b)-exp_minus((72-k)*gap)[1]*u[0]
         for k,((x,e),(a,b)) in enumerate(zip(inputs['lag_pairs_T72'],inputs['lag_pairs_T36']))]
    assert min(l)>0
    assert l[3]/u[1] > exp_minus(2*Q('.975050'))[1]
    mean = l[2]/u[1]
    poly, err = inputs['quadratic_polynomial_T72']
    poly += 3*err
    var_bound = poly/l[1]
    ylo, yhi = Q('.38196601124'), Q('.38196601126')
    # y=(3-sqrt(5))/2.
    assert (3-2*yhi)**2 < 5 < (3-2*ylo)**2
    high, low = Q('.459'), Q('.35819')
    assert high**6 + low**6 > budget
    assert high+low-2*yhi > 0
    assert (high+low-2*yhi)*mean + ylo*ylo - high*low > var_bound
    assert high < exp_minus(Q('.77870'))[0]
    print("conditional transverse sector and visible edge: 0.77870 < E <= 0.975050")
    print("fourth transverse level counted as a distinct line: E4 > 0.97563048 if present")
    print("first-star sum r^6 < 0.011463052; second-star reserve >= 0.20298263^6")
    # Holder interpolation of the normalized first, third, and sixth moments.
    moment6 = Q('.00253637')
    assert (moment6*u[0])**2 * u[1]**3 < l[3]**5
    assert moment6/budget > Q('.2212')
    print("one visible line has fraction > 0.2212 at finite positive energy")
    # Below this cutoff the fourth-ordered-energy bound ensures at most three.
    emin, emax = exp_minus(Q('.97563'))
    near_edge = (l[3]-emax**2*u[1])/(u[0]*high*(high**2-emin**2))
    assert near_edge > Q('.0017408') and near_edge/3 > Q('.0005802')
    print("E < 0.97563: one of the first three sector levels has weight > 0.0005802")
    # R is the largest ratio in the sector, including dark levels. For each
    # possible R, a sufficiently high cutoff admits only the three largest
    # distinct ratios and excludes E>=1.12. Upper endpoints make the set
    # tested on a grid cell smaller and its fraction bound conservative.
    start, step = Q('.37717'), Q('.0001')
    assert start**2 < l[3]/u[1]
    r4up = exp_minus(Q('.97563048'))[1]
    cutoff = exp_minus(Q('1.12'))[1]
    for j in range(819):
        left = start+j*step
        right = left+step
        x = max(cutoff, min(r4up, sixth_root_upper((budget-left**6)/3)))
        assert x < right
        lower = (l[3]-x*x*u[1])/(u[0]*right*(right*right-x*x))
        assert lower > Q('.2404')
    assert right >= high
    print("E < 1.12 within the first three sector levels: total > 0.2404, one line > 0.0801")
    for label, (amin,amax), cum, bright in (
        ('0.98', exp_minus(Q('.98')), '.01453', '.00363'),
        ('1.00', exp_minus(Q('1')), '.06653', '.01663'),
        ('1.10', exp_minus(Q('1.10')), '.22800', '.15309'),
        ('1.20', exp_minus(Q('1.20')), '.31103', '.20598'),
        ('log(4)', (Q(1,4), Q(1,4)), '.38966', '.21900')):
        lower = (l[3] - amax**2*u[1])/(u[0]*high*(high**2 - amin**2))
        assert lower > Q(cum)
        # Number of distinct visible poles with E < cutoff is at most floor(B/a^6).
        count = budget // amin**6
        leak = min(amax**6, amax**5*(poly/l[0])/(ylo-amax)**2)
        assert max(lower/count, (moment6-leak)/budget) > Q(bright)
        print(f"E < {label}: cubic-polynomial cumulative fraction > {cum}, one line > {bright}")
    print("contact included in all equal-time denominators")


HISTORY_SHA = '63822d1a17a42585878f4ffccad23635230a031126a9c485f6fa8f713d715d9e'
INPUT_SHA = '929dfbd8c2d294ee08c2be4aee4a0f4c8ce2ed487a5058885689c953302b186b'

if __name__ == '__main__':
    base = Path(__file__).resolve().parent
    inp = Path(sys.argv[1]) if len(sys.argv)>1 else base.parent/'retrospective'/'vacuum_inputs.json'
    synthetic()
    check(read(inp, INPUT_SHA), read(base/'admitted-vacuum.json', HISTORY_SHA))
