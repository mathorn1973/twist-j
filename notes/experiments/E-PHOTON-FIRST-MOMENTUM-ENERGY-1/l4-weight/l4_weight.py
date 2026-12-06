"""Cumulative fractions of the true vacuum magnetic strength on the four-cube."""
import argparse
import json
import hashlib
import sys
import math
from pathlib import Path

BASE = Path(__file__).resolve().parent
MANIFEST = '818c146f98f6b6ba107f93c6be58b1c321374aabd155699c8345f7567124d308'


def input_purity(experiment):
    ledger = (BASE / 'inputs.sha256').read_bytes()
    if hashlib.sha256(ledger).hexdigest() != MANIFEST:
        raise ValueError('Input digest ledger changed')
    for line in ledger.decode().splitlines():
        digest, source = line.split(maxsplit=1)
        if hashlib.sha256((experiment/source).read_bytes()).hexdigest() != digest:
            raise ValueError('Unexpected published input: '+source)
    geometry = json.loads((experiment/'purity-recovery/L4-result.json').read_text())
    control = json.loads((experiment/'purity-recovery/control-result.json').read_text())
    if not (geometry['accepted'] and geometry['qualifies'] and control['accepted']):
        raise ValueError('Physical purity or its independent control is unqualified')
    return geometry['lower_P']


def run(experiment, purity):
    sys.path.insert(0,str(experiment))
    from analyze import error, load_chains
    from orbit_analysis import result as check_orbit
    from vacuum_cube import moments
    root=experiment/'orbit-blocks'
    for t in (16,128):
        certified = check_orbit(root,t)
        if certified[2]!='PASS':raise ValueError('Unqualified orbit stream')
    b = (1+math.sqrt(2*purity-1))/2
    a=(1-b)/b
    gap=-math.log(a)/16
    gamma=a**7/b
    _,_,_,s,es=moments(root,16)
    _,_,_,c,ec=moments(root,128)
    long=load_chains(root,4,128)
    s_hi=s+3*es
    high=c+3*ec
    back=[math.exp(-(128-d)*gap)*high[0] for d in range(5)]
    low=[m-3*e-gamma*sh-rev for m,e,sh,rev in zip(c,ec,s_hi,back)]
    first=low[1]/high[0]; rlo=low[2]/high[1];rhi=high[2]/low[1]
    reference_energy=2*math.asinh(math.sin(math.pi/4))
    y=math.exp(-reference_energy)
    p=long['C3']-2*y*long['C2']+y*y*long['C1']
    pup=p.mean()+3*error(p)
    var=pup/low[1]
    if pup < 0: raise ValueError('Measured positive polynomial upper below zero')
    result=dict(purity=purity,b=b,excited_ratio=a,gap_lower=gap,excited_factor=gamma,reference_y=y,
                long_quadratic=[float(p.mean()),float(error(p))],
                scaled_vacuum_lag_low=[float(x) for x in low],scaled_vacuum_lag_high=list(high),
                measured_first_over_zero=first,tilted_mean=[rlo,rhi],tilted_variance_upper=var,windows=[])
    for speed in (1.05,1.5,2.):
        cut=2*math.asinh(speed*math.sin(math.pi/4));h=math.exp(-cut);rmax=math.exp(-gap)
        delta=max(0.,rlo-h);prob=delta**2/(var+delta**2)
        cant=first*max(prob,prob**2/rhi)
        # Covariance with the indicator bounds the conditional mean of r
        # on the selected set; Jensen converts its reciprocal to oscillator strength.
        if prob>0:
            restricted=first*prob/(rhi+math.sqrt(var*(1-prob)/prob))
        else:
            restricted=0.
        # Lower bound signed numerator with the upper contamination for C3;
        # contamination from subtracting h^2 C1 can only improve this bound.
        signed=long['C3']-h*h*long['C1']
        num=signed.mean()-3*error(signed)-gamma*s_hi[3]-back[3]
        weight=max(0,num/(high[0]*rmax*(rmax*rmax-h*h)))
        # The same idea with a covariance-preserving polynomial C2-h*C1.
        linear=long['C2']-h*long['C1']
        num2=linear.mean()-3*error(linear)-gamma*s_hi[2]-back[2]
        weight2=max(0,num2/(high[0]*rmax*(rmax-h)))
        result['windows'].append(dict(speed=speed,energy_cut=cut,cantelli_tilted=prob,
                                      cantelli_equal=cant,restricted_mean_equal=restricted, signed_cubic=weight,signed_quadratic=weight2,
                                      signed_cubic_mean=float(signed.mean()),signed_cubic_se=float(error(signed))))
    return result

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--experiment',type=Path,default=BASE.parent)
    args=ap.parse_args()
    print(json.dumps(run(args.experiment.resolve(),input_purity(args.experiment)),indent=2))
