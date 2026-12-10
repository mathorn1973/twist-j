#!/usr/bin/env python3
"""NON-CANONICAL exploratory fixed-H3 prepared current receiver.

Result-exposed candidate discovered by bounded search; not a formal probe.
It is a NEW preparation, not a native preparation or append-only completion
of the old PR2352 source. The fixed CLK references change ramified residues
which native steps cannot change on those old blocked source ports.
"""
import json,hashlib
from collections import Counter
import native_h3_integer as z

C=(1,0,2,1)
assert C==z.add(z.scale(2,z.J),z.mul(z.Delta,z.power(z.rho,4)))
MATERIAL={'ONE':z.ONE,'J2':z.mul(z.J,z.J),'INVJ2':z.mul(z.I,z.I)}
RAW_W={'ONE':(5,-5,5,-5,5),'J2':(-5,5,5,5,-5),'INVJ2':(15,15,-15,15,15)}
T=312

def seed(family,k,m,n):
    d=MATERIAL[family];f=[z.ZERO]*32
    for x in range(4):
        for y in range(2):
            f[z.slot(x,y,0)]=d;f[z.slot(x,y,1)]=z.neg(d)
            f[z.slot(x,y,2)]=z.scale(-2 if x==0 else 2 if x==2 else 0,z.ONE)
    f[z.slot(0,0,3)]=z.scale(2,z.power(z.rho,k))
    f[z.slot(2,0,3)]=z.neg(f[z.slot(0,0,3)])
    for x,sgn,g,e in ((1,1,z.J,m),(3,-1,z.I,n)):
        a=z.mul(z.power(z.rho,e),d)
        f[z.slot(x,0,0)]=a;f[z.slot(x,0,1)]=z.neg(a)
        f[z.slot(x,1,0)]=z.neg(z.mul(g,a));f[z.slot(x,1,1)]=z.mul(g,a)
        for y in range(2):f[z.slot(x,y,2)]=z.scale(sgn,C)
    return tuple(f)

def expected_delta(family,negative):
    return {'ONE':((4,0),(0,4)), 'J2':((0,0),(0,1)), 'INVJ2':((0,0),(1,0))}[family][negative]

def expected_flux(family,negative):
    return {'ONE':(60,-60),'J2':(130,-65),'INVJ2':(390,-195)}[family][negative]

def expected_period(family,negative):
    return 130 if family=='ONE' else 120 if negative else 12

def ready_phase(field,initial):
    rad=[i for i in range(32) if i%4>=2]
    if any(field[i]!=initial[i] for i in rad):return None
    phases=[]
    for x in (1,3):
        sites=[z.slot(x,y,r) for y in range(2) for r in (0,1)]
        hits=[e for e in range(5) if all(field[i]==z.mul(z.power(z.rho,e),initial[i]) for i in sites)]
        if len(hits)!=1:return None
        phases.append(hits[0])
    for x in(0,2):
        for y in range(2):
            for r in(0,1):
                if field[z.slot(x,y,r)]!=initial[z.slot(x,y,r)]:return None
    return tuple(phases)

def run_case(family,k,p0,m,n):
    initial=seed(family,k,m,n);field,p=initial,p0
    ac=z.account(initial);negative=RAW_W[family][k]*(-1 if p0 else 1)<0
    wanted=expected_delta(family,negative)
    digest=hashlib.sha256();flow=[0]*4;vertical=[0,0]
    hh=[z.ZERO]*4;words=[z.ZERO]*4;counts=Counter();first_ready=first_complete=None
    inventory=set([initial]);states=[];backreaction=0
    for t in range(1,T+1):
        result,next_p,cut,tags,flux=z.step(field,p)
        assert z.account(cut)==z.account(result)==ac
        assert z.inverse(result,next_p)==(field,p)
        for event in flux:
            a,b,rail,x,y,dq,dh,dw,admitted=event
            counts['C_accept' if admitted else 'C_refuse']+=1
            if rail==3:
                flow[x]+=dq;hh[x]=z.add(hh[x],dh);words[x]=z.add(words[x],dw)
            else:vertical[y]+=dq
        counts.update('B'+str(tag) for tag in tags)
        if any(tag for site,tag in enumerate(tags) if (site//2)%2):backreaction+=1
        field,p=result,next_p
        digest.update((json.dumps([t,p,cut,field,tags],separators=(',',':'))+'\n').encode())
        if p==p0 and first_ready is None:
            r=ready_phase(field,initial)
            if r is not None:first_ready=(t,r)
        if first_complete is None and (field,p)==(initial,p0):first_complete=t
        if m==n==0:states.append((field,p))
    assert field==seed(family,k,(m+wanted[0])%5,(n+wanted[1])%5) and p==p0
    assert flow==[expected_flux(family,negative)]*4 and vertical==[0,0]
    assert all(v==hh[0] for v in hh)
    assert first_complete==expected_period(family,negative)
    assert ac[:2]==(z.ZERO,z.ZERO) and ac[3]==(112 if family=='ONE' else 202)
    if m==n==0:
        # Literal full backward recovery for all thirty blank-record inputs.
        u,v=field,p
        for _ in range(T):u,v=z.inverse(u,v)
        assert (u,v)==(initial,p0)
        # The same autonomous trajectory supplies an independently marked
        # incoming reference, temporary feedback, and a literal full return.
        # A negative J2/INVJ2 ready cycle has TWO direct odd-site pulses,
        # each followed by recovery: 4 ticks per 24, repeated 13 times.
        assert backreaction== (48 if family=='ONE' else 52 if negative else 0), (family,k,p0,backreaction)
    return {'family':family,'k':k,'initial_bit':p0,'memory':[m,n],
            'negative_target_and_actual':negative,'memory_delta':wanted,
            'initial_account':ac,'first_ready':first_ready,'least_complete_period':first_complete,
            'current_Q_312':flow,'current_H_312':hh,'current_word_312':words,
            'vertical_Q_312':vertical,'odd_site_B_ticks':backreaction,
            'counts':dict(counts),'trajectory_sha256':digest.hexdigest()}

def main():
    rows=[];digest=hashlib.sha256()
    for family in MATERIAL:
        for k in range(5):
            for p in (0,1):
                for m in range(5):
                    for n in range(5):
                        r=run_case(family,k,p,m,n);rows.append(r);digest.update(r['trajectory_sha256'].encode())
    blank=[r for r in rows if r['memory']==[0,0]]
    signatures={False:set(),True:set()}
    for r in blank:signatures[r['negative_target_and_actual']].add(tuple(r['memory_delta']))
    assert not signatures[False]&signatures[True]
    # One mathematical fixed harmonic reading of the written blank record.
    for negative,ss in signatures.items():
        for m,n in ss:
            reading=z.trace(z.mul(z.J,z.power(z.rho,m)))+z.trace(z.power(z.rho,n))
            assert reading==(2 if negative else 7)
    output={'status':'PASS','scope':'NEW supplied 32-word 4x2 preparation, only unchanged full H3 steps',
            'not_a_native_preparation_from_PR2352':True,'T':T,'cases':len(rows),
            'source_commit':'1317209e2fa3a8165513d9910f866e9348dc09e6','c':C,
            'all_trajectory_hashes_sha256':digest.hexdigest(),'blank_record_signatures':
            {'positive':sorted(signatures[False]),'negative':sorted(signatures[True])},
            'certified_pair_count':z.certified_pair.cache_info().currsize,
            'certified_B_cell_count':z.certified_B.cache_info().currsize,'rows':rows}
    print(json.dumps(output,sort_keys=True,indent=2))

if __name__=='__main__':main()
