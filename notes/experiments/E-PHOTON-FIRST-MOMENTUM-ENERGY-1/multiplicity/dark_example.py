"""An abstract positive transfer satisfying the vacuum bounds, with a dark first line."""
from fractions import Fraction as Q
from pathlib import Path
import sys
from verify import exp_minus, read, INPUT_SHA, HISTORY_SHA


def check(inp, hist):
    # Three distinct transverse levels in the first star and one in the second;
    # cubic symmetry gives twelve states at each listed ratio. A zero-transfer
    # multiplet allows an arbitrary equal-time contact; the vacuum is unique.
    dark, bright, high_energy, other_star = map(Q, ('.395','.381','.19','.205'))
    ratios = (dark, bright, high_energy, other_star)
    partition = 1+12*sum(r**6 for r in ratios)
    purity = (1+12*sum(r**12 for r in ratios))/partition**2
    assert purity > hist['purity_lower']
    assert 1/(1+12*sum(r**36 for r in ratios)) > inp['full_vacuum_probability_lower_T36']
    u = [x+3*e for x,e in inp['lag_pairs_T72']]
    l = [x-3*e-inp['excited_comparison_factor']*(a+3*b)
         - exp_minus((72-k)*inp['neutral_gap_lower'])[1]*u[0]
         for k,((x,e),(a,b)) in enumerate(zip(inp['lag_pairs_T72'],inp['lag_pairs_T36']))]
    rows = {x['mode']: x for x in hist['true_magnetic_vacuum_T36_T72']['rows'] if x['sensor']=='sin'}
    assert rows[2]['mean_r'][0]< other_star < rows[2]['mean_r'][1]
    poly,serr = inp['quadratic_polynomial_T72']
    ylo,yhi=Q('.38196601124'),Q('.38196601126')
    # Set the unnormalized measured scale p0(72) C_vac(0)=.366 by scaling
    # the source. Changing epsilon moves strength only from the contact to the
    # lowest transverse level and never changes the transfer or its purity.
    scale = Q('.366')
    print('synthetic first-star energies ordered by ratios 0.395 > 0.381 > 0.19')
    print(f'synthetic neutral s=6 purity {float(purity):.9f}')
    for epsilon in (Q(0), Q('.0001')):
        weights = [epsilon, Q('.86'), Q('.025'), Q('.115')-epsilon]
        source_ratios = [dark, bright, high_energy, Q(0)]
        moments = [scale*sum(w*r**j for w,r in zip(weights,source_ratios)) for j in range(5)]
        assert sum(weights)==1 and all(low<val<up for low,val,up in zip(l,moments,u))
        assert rows[1]['mean_r'][0]*moments[1] < moments[2] < rows[1]['mean_r'][1]*moments[1]
        # Bound the true vacuum polynomial by a deliberately strict check:
        # it falls inside even the raw three-SE band used for its upper bound.
        qlo=moments[3]-2*yhi*moments[2]+ylo*ylo*moments[1]
        qhi=moments[3]-2*ylo*moments[2]+yhi*yhi*moments[1]
        assert poly-3*serr<qlo<=qhi<poly+3*serr
        print(f'first-line fraction {float(epsilon):.4f}; all five vacuum moments and polynomial admitted')
    print('affine endpoint checks cover every first-line fraction from 0 to 0.0001')

    # A second, entirely dark transverse level leaves the same source at the
    # two endpoints epsilon=0. Individual weak weights can also be chosen
    # independently throughout a square; its four corners certify all affine bounds.
    second_dark=Q('.39')
    two_purity=(1+12*(sum(r**12 for r in ratios)+second_dark**12))/(partition+12*second_dark**6)**2
    assert two_purity>hist['purity_lower']
    assert 1/(1+12*(sum(r**36 for r in ratios)+second_dark**36))>inp['full_vacuum_probability_lower_T36']
    for e1 in (Q(0),Q('.0001')):
        for e2 in (Q(0),Q('.0001')):
            w=[e1,e2,Q('.86'),Q('.025'),Q('.115')-e1-e2]
            rr=[dark,second_dark,bright,high_energy,Q(0)]
            m=[scale*sum(x*r**j for x,r in zip(w,rr)) for j in range(5)]
            assert sum(w)==1 and all(low<val<up for low,val,up in zip(l,m,u))
            assert rows[1]['mean_r'][0]*m[1]<m[2]<rows[1]['mean_r'][1]*m[1]
            assert poly-3*serr<m[3]-2*yhi*m[2]+ylo*ylo*m[1]
            assert m[3]-2*ylo*m[2]+yhi*yhi*m[1]<poly+3*serr
    print(f'two lowest levels can both be dark; synthetic neutral purity {float(two_purity):.9f}')
    print('both first-line fractions can vary independently from 0 through 0.0001')


if __name__=='__main__':
    base=Path(__file__).resolve().parent
    inp=Path(sys.argv[1]) if len(sys.argv)>1 else base.parent/'retrospective'/'vacuum_inputs.json'
    check(read(inp,INPUT_SHA),read(base/'admitted-vacuum.json',HISTORY_SHA))
