"""Mixing of spatial windings, hot-end relaxation and direct endpoint checks."""
import math
import numpy as np


def transport(fast, names, warm, node_columns, is_cube):
    at=lambda key: fast[:,:,names.index(key)]
    nstarts=fast.shape[0]
    values=[]
    for j in range(nstarts):
        last_state={};hot_visits=set();changes=[0,0]
        for hot,physical,peak in zip(at('walker0')[j],at('walker1')[j],at('spatial_peak')[j]):
            hot_visits.add(int(hot))
            w=int(physical)
            state=0 if peak<=.25 else 1 if peak>=.75 else None
            if state is None: continue
            if w in last_state and w in hot_visits and state!=last_state[w]:
                changes[state]+=1
            last_state[w]=state
            hot_visits.discard(w)
        peak=at('spatial_peak')[j]
        conditional=[]
        for flag in (0,1):
            arr=peak[at('sewn')[j]==flag]
            hard=np.where(arr<=.25,0,np.where(arr>=.75,1,-1));hard=hard[hard>=0]
            conditional.append(dict(low=int((hard==0).sum()),high=int((hard==1).sum()),
                up=int((np.diff(hard)==1).sum()),down=int((np.diff(hard)==-1).sum())))
        a=warm[j];hot=a[a[:,1]==0];hot=hot[hot[:,0]<0]
        axis=0 if j in (2,3,6,7) else 2 if j in (4,5) else None
        release=[]
        if axis is not None:
            for k in [axis,axis+6]:
                times=hot[np.abs(hot[:,node_columns.index('flux'+str(k))])<=.5,0]
                release.append(int(times[0]) if len(times) else None)
        values.append(dict(walker_hot_return_change_to_low_high=changes,
            conditional=conditional,first_hot_abs_flux_below_half=release))
    ok=all(sum(v['walker_hot_return_change_to_low_high'])>=1 and
           all(t is not None for t in v['first_hot_abs_flux_below_half']) and
           all(min(c['low'],c['high'])>=8 and min(c['up'],c['down'])>=2 for c in v['conditional'])
           for v in values)
    both=all(sum(v['walker_hot_return_change_to_low_high'][side] for v in values)>=2 for side in (0,1))
    return dict(accepted=bool(ok and both) if is_cube else None,starts=values)


def topology(fast,names,physical,control,odds,cohort,error,rhat,exact):
    direct=fast[:,:,names.index('sewn')]; rb=fast[:,:,names.index('rb')]
    if not np.isin(direct,[0,1]).all() or not ((rb>=0)&(rb<=1)).all():
        raise ValueError('Invalid topology probability')
    output={};ok=True
    for name,a in [('direct',direct),('virtual',rb)]:
        allc=cohort(a,odds);halves=[cohort(half,odds) for half in np.split(a,2)]
        z=abs(halves[0]['logP']-halves[1]['logP'])/max(1.e-100,math.hypot(*[c['SE_logP'] for c in halves]))
        ph=all(c['logP']<=3*c['SE_logP'] for c in [allc,*halves])
        direct_ok=not control or abs(allc['logP']-math.log(exact))<=.015+5*allc['SE_logP']
        rh=rhat(a)
        output[name]=dict(pooled=allc,cohorts=halves,cohort_z=z,rhat=rh,physical=ph,
                          control_fixture_agrees=direct_ok if control else None)
        ok=ok and z<=3 and rh<=1.10 and ph and direct_ok and allc['lower_P']<1
    d=rb-direct
    output['matched_virtual_minus_direct']=[]
    for a in [d,*np.split(d,2)]:
        se=error(a);mean=float(a.mean())
        chk=abs(mean)<=.002+4*se
        output['matched_virtual_minus_direct'].append(dict(mean=mean,SE=se,agrees=chk))
        ok=ok and chk
    if not np.array_equal(physical,direct[:,1::2][:,::(direct.shape[1]//2//physical.shape[1])]):
        raise ValueError('Endpoint topology registration')
    output['accepted']=bool(ok)
    return output
