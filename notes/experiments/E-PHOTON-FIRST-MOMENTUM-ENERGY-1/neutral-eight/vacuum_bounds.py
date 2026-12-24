"""Vacuum bounds from qualified neutral-sector native endpoints only."""
import json
import sys
import math
from pathlib import Path


def infer(summary):
    if summary.get('ensemble')!='center-neutral' or summary['target']!='cube8':raise ValueError('Expected projected native L8 target')
    if not summary['qualifies']:
        return {'qualified':False,'reason':'the projected ensemble or purity threshold failed'}
    p=summary['pooled']['lower_P'];b=(1+math.sqrt(2*p-1))/2;R=(1-b)/b
    gamma=R*(1+R)
    low,high=0.,1.
    for _ in range(64):
        mid=(low+high)/2
        if (1+12*mid**2)/(1+12*mid)**2>p:low=mid
        else:high=mid
    rmax=high**(1/16)
    s,m=summary['conditional']['0'],summary['conditional']['1']
    up=lambda pair:pair[0]+3*pair[1]
    down=lambda pair:pair[0]-3*pair[1]
    U=[up(m['C'+str(i)]) for i in range(5)]
    L=[max(0.,down(m['C'+str(i)])-gamma*up(s['C'+str(i)])) for i in range(5)]
    rat=max([(L[j]/U[i])**(1/(j-i)) for j in range(1,5) for i in range(j) if U[i]>0]+[0])
    edge=None if not rat else -math.log(rat)
    mlo=L[2]/U[1] if U[1]>0 else 0
    mhi=U[2]/L[1] if L[1]>0 else None
    var=up(m['native_variance'])/L[1] if L[1]>0 else None
    fracs={}
    for en in ('0.75','0.77870','0.80','0.85','0.90','0.95','1.00','log3','1.13','1.22','log4'):
        h=1/3 if en=='log3' else (.25 if en=='log4' else math.exp(-float(en)))
        if h>=rmax:fracs[en]={'weight_lower':0};continue
        signed=down(m['G'+en])-gamma*min(up(s['H'+en+'_'+tag]) for tag in ('0.85','0.90','0.95'))
        wsigned=max(0.,signed/(U[0]*rmax*(rmax*rmax-h*h)))
        wc=0
        if mhi is not None and var is not None and var>=0 and mlo>h:
            q=(mlo-h)**2/(var+(mlo-h)**2)
            cond=min(rmax,mhi+math.sqrt(var*(1-q)/q))
            wc=(L[1]/U[0])*q/cond
        fracs[en]={'weight_lower':max(wsigned,wc),'signed':wsigned,'cantelli':wc}
        val=-math.log(h)
        if wsigned>0 and (edge is None or val<edge):edge=val
    return {'qualified':True,'neutral_purity_lower':p,'R':R,'gamma':gamma,'neutral_sector_floor':-math.log(rmax),
            'upper_visible':edge,'scaled_lower':L,'scaled_upper':U,'native_tilted_variance_upper':var,
            'full_equal_time_fractions':fracs}


if __name__=='__main__':print(json.dumps(infer(json.loads(Path(sys.argv[1]).read_text())),indent=2,allow_nan=False))
