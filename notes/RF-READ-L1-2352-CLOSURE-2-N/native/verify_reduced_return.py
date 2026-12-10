#!/usr/bin/env python3
"""Exact first-normal-return intertwiner and all 50 phase/bit states.

NON-CANONICAL. Checks the written algebraic derivation against literal H3
on all 3*5*5*2*5*5=3750 normal field states. No scientific source mutation.
"""
import json,hashlib
from collections import Counter
import native_h3_integer as z
import verify_prepared_receiver as r

ACTIVE={'ONE':{1:1,2:2,3:2,4:1},'J2':{1:2,4:2},'INVJ2':{2:1,3:1}}

def normal(family,a,b,m,n):
    field=list(r.seed(family,0,m,n))
    plus,minus=z.power(z.rho,a),z.power(z.rho,b)
    u,v=z.add(plus,minus),z.sub(plus,minus)
    for x,value in enumerate((u,v,z.neg(u),z.neg(v))):field[z.slot(x,0,3)]=value
    return tuple(field)

def direct_tag(family,a,b):
    if a==b:return 'even',ACTIVE[family].get(a,0)
    if (a,b)==(4,0):return 'odd',{'ONE':1,'J2':2,'INVJ2':0}[family]
    if (a,b)==(0,4):return 'odd',{'ONE':2,'J2':0,'INVJ2':1}[family]
    return 'none',0

def reduced(family,state):
    a,b,p=state
    aa,bb=(a+(p==1))%5,(b+(p==0))%5
    where,tag=direct_tag(family,aa,bb)
    dm=int(where=='odd' and tag==1)
    dn=int(where=='odd' and tag==2)
    newp=p if tag else 1-p
    # Actual C flux on the active two horizontal row-zero bonds.
    old_u=z.add(z.power(z.rho,a),z.power(z.rho,b))
    old_v=z.sub(z.power(z.rho,a),z.power(z.rho,b))
    new_u=z.add(z.power(z.rho,aa),z.power(z.rho,bb))
    new_v=z.sub(z.power(z.rho,aa),z.power(z.rho,bb))
    old,new=(old_u,new_u) if p else (old_v,new_v)
    dh=z.sub(z.h(new),z.h(old));dq=z.q(new)-z.q(old)
    flux=[0]*4;hh=[z.ZERO]*4
    for x in range(p,p+4,2):flux[x%4]=dq;hh[x%4]=dh
    return (aa,bb,newp),1+bool(tag),(dm,dn),where,tag,flux,hh

def cycles(family):
    domain={(a,b,p) for a in range(5) for b in range(5) for p in (0,1)}
    assert {reduced(family,s)[0] for s in domain}==domain
    result=[]
    while domain:
        s=min(domain);start=s;cycle=[];time=0;dm=dn=0;flux=[0]*4;hh=[z.ZERO]*4
        while s in domain:
            domain.remove(s);cycle.append(s)
            out,t,inc,where,tag,qflow,hflow=reduced(family,s)
            time+=t;dm+=inc[0];dn+=inc[1]
            flux=[a+b for a,b in zip(flux,qflow)]
            hh=[z.add(a,b) for a,b in zip(hh,hflow)];s=out
        assert s==start and len(set(flux))==1 and len(set(hh))==1
        result.append({'states':cycle,'normal_steps':len(cycle),'native_ticks':time,
                       'memory_increment_integer':[dm,dn],'memory_increment_mod5':[dm%5,dn%5],
                       'Q_flux':flux,'H_flux':hh})
    return result

def main():
    digest=hashlib.sha256();count=0
    for family in r.MATERIAL:
        for a in range(5):
            for b in range(5):
                for p in(0,1):
                    ns,tick_count,inc,where,tag,qpred,hpred=reduced(family,(a,b,p))
                    for m in range(5):
                        for n in range(5):
                            start=normal(family,a,b,m,n);field,bit=start,p
                            total=[0]*4;hh=[z.ZERO]*4
                            for tick in range(tick_count):
                                before=field;beforep=bit
                                field,bit,cut,tags,flux=z.step(field,bit)
                                assert z.inverse(field,bit)==(before,beforep)
                                assert z.account(field)==z.account(cut)==z.account(start)
                                expected_tag=tag if tick==0 else 3-tag
                                allowed_x=(0,2) if where=='even' else (1,3)
                                assert tags==tuple(expected_tag if y==0 and x in allowed_x else 0
                                                   for x in range(4) for y in range(2))
                                for _,_,rail,x,y,dq,dh,_,_ in flux:
                                    if rail==3:
                                        total[x]+=dq;hh[x]=z.add(hh[x],dh)
                                    else:assert dq==0 and dh==z.ZERO
                                digest.update((json.dumps([family,a,b,p,m,n,tick,field],separators=(',',':'))+'\n').encode())
                            aa,bb,pp=ns
                            assert (field,bit)==(normal(family,aa,bb,(m+inc[0])%5,(n+inc[1])%5),pp)
                            assert total==qpred and hh==hpred
                            count+=1
    graph={family:cycles(family) for family in r.MATERIAL}
    initial=[]
    for family in r.MATERIAL:
        for k in range(5):
            for p in(0,1):
                item=next(c for c in graph[family] if (k,k,p) in c['states'])
                w=item['Q_flux'][0];old=r.RAW_W[family][k]*(-1 if p else 1)
                assert w*old>0
                assert r.T%item['native_ticks']==0
                multiplier=r.T//item['native_ticks']
                delta=tuple((a*multiplier)%5 for a in item['memory_increment_integer'])
                assert delta==r.expected_delta(family,old<0)
                assert w*multiplier==r.expected_flux(family,old<0)
                initial.append({'family':family,'k':k,'p':p,'native_ready_cycle':item['native_ticks'],
                    'memory_delta_312':delta,'Q_flux_312':w*multiplier})
    print(json.dumps({'status':'PASS','normal_states_checked':count,
        'trace_sha256':digest.hexdigest(),'all_normal_phase_cycles':graph,'initial_diagonal_classification':initial},
        sort_keys=True,indent=2))

if __name__=='__main__':main()
