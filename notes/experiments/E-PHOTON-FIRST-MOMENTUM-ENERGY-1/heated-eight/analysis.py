"""Topology odds, full-covariance conditional means, and frozen mixing gates."""
import argparse
import json
import math
from pathlib import Path
import numpy as np
from drive import SETTINGS
from gates import topology,transport
from fixture import exact as neutral_exact


def load(file):
    with file.open() as f: names=f.readline().split()
    a=np.loadtxt(file,skiprows=1,ndmin=2)
    assert a.shape[1]==len(names) and np.isfinite(a).all()
    return names,a


def error(a):
    c,n=a.shape
    vals=[a.mean(axis=1).std(ddof=1)/math.sqrt(c)]
    for width in (1,2,4,8,16,32,64,128,256,512,1024):
        if n%width or n//width<4:continue
        b=a.reshape(c,n//width,width).mean(axis=2)
        vals.append(math.sqrt(np.var(b,axis=1,ddof=1).sum()/(n//width))/c)
    return float(max(vals))


def rhat(a):
    c,n=a.shape
    b=a.reshape(c,2,n//2).reshape(2*c,n//2)
    within=float(b.var(axis=1,ddof=1).mean());between=float(b.mean(axis=1).var(ddof=1))
    if within==0:return 1. if between==0 else 1.e20
    m=n//2
    return math.sqrt((m-1)/m+between/within)


def cohort(flags,odds):
    p=float(flags.mean());se=error(flags)
    if not 0<p<1:raise ValueError('A topology is absent')
    lower=max(0.,p-3*se)
    return {'fraction':p,'SE_fraction':se,'P':p/(1-p)/odds,'logP':math.log(p/(1-p)/odds),
            'SE_logP':se/(p*(1-p)),'lower_P':lower/(1-lower)/odds}


def check(target,raw):
    _,N,starts,_,count,odds,stride,_=SETTINGS[target]
    s=SETTINGS[target][0][3]
    d=raw/target
    eps=[];nodes=[];fast=[];warm=[]
    for start in range(starts):
        ne,e=load(d/f'start-{start}'/'endpoint.tsv');nd,z=load(d/f'start-{start}'/'nodes.tsv')
        assert e.shape[0]==count//stride and np.array_equal(e[:,0],np.arange(0,count,stride))
        nf,v=load(d/f'start-{start}'/'fast.tsv')
        assert v.shape[0]==2*count and np.array_equal(v[:,0],np.repeat(np.arange(count),2)) and np.array_equal(v[:,1],np.tile([0,1],count))
        fast.append(v);warm.append(z[z[:,0]<0]);z=z[z[:,0]>=0]
        assert np.array_equal(z[:,0],np.repeat(np.arange(0,count,128),N+1))
        assert np.array_equal(z[:,1],np.tile(np.arange(N+1),count//128))
        eps.append(e);nodes.append(z.reshape(count//128,N+1,-1))
    E=np.stack(eps);G=np.stack(nodes);F=np.stack(fast)
    def col(name):return E[:,:,ne.index(name)]
    def nc(j,name):return G[:,:,j,nd.index(name)]
    flags=col('sewn');assert np.isin(flags,[0,1]).all()
    fflag=F[:,:,nf.index('sewn')];rbflag=F[:,:,nf.index('rb')]
    absent=[]
    for name,test in [('stride',flags),('fast_direct',fflag),('virtual',rbflag)]:
        for k,arr in enumerate([test,*np.split(test,2)]):
            if not 0<arr.mean()<1: absent.append([name,k,float(arr.mean())])
    if absent:
        return dict(target=target,ensemble='center-neutral-heated-s8',accepted=False,qualifies=False,
                    reason='one or more pooled or cohort topology odds are not estimable',absent=absent)
    allc=cohort(flags,odds);coh=[cohort(a,odds) for a in (flags[:starts//2],flags[starts//2:])]
    z=abs(coh[0]['logP']-coh[1]['logP'])/max(1.e-100,math.hypot(*[c['SE_logP'] for c in coh]))
    physical=all(c['logP']<=3*c['SE_logP'] for c in [allc,*coh])
    # Use reported counts before the last stride-length tail interval.
    last=int(E[0,-1,0])
    edge_lower=min(float(col(f'a{j}')[:,-1].min())/(last+1) for j in range(N))
    trips=[int(v) for v in col('trips')[:,-1]]
    # Within-chain complete there-and-back passages, not just pooled half trips.
    roundtrips=[]
    for c in range(starts):
        seen={};cnt={}
        for k in range(flags.shape[1]):
            for side,ids in ((0,col('walker0')),(1,col('walker1'))):
                w=int(ids[c,k]);cnt.setdefault(w,0)
                if w in seen and seen[w]!=side:cnt[w]+=1
                seen[w]=side
        roundtrips.append(sum(i//2 for i in cnt.values()))
    worst={};rhat_fields={};conditional_counts={};feature={};moves=10**20;top_min=10**20
    def record(key,val):
        rhat_fields[key]=float(val)
        if not worst or val>worst['value']:worst.update(key=key,value=val)
    for j in range(N+1):
        for key in ('sewn','slope','bulk1','bulk2',*(f'plane{k}' for k in range(12)),*(f'flux{k}' for k in range(12))):
            a=nc(j,key);record(f'{j}-{key}',rhat(a))
            if key.startswith(('plane','flux')):record(f'{j}-{key}-squared',rhat(a*a))
        for inds in ((0,1,3),(2,4,5),(6,7,9),(8,10,11),tuple(range(12))):
            a=sum(nc(j,'flux'+str(i))**2 for i in inds)
            record(f'{j}-flux-norm-{inds}',rhat(a))
    node_cond_min=10**20
    if target!='control':
        # Center the physical flux or its second moment by the node AND the
        # sector mean, and use the influence of the topology denominator.
        for j in range(N+1):
            for bit in (0,1):
                sel=nc(j,'sewn')==bit
                conditional_counts[f'{j}-{bit}']=sel.sum(axis=1).tolist()
                node_cond_min=min(node_cond_min,int(sel.sum(axis=1).min()))
                if not sel.any():continue
                values={f'flux{i}':nc(j,f'flux{i}') for i in range(12)}
                values.update({key+'-squared':v*v for key,v in list(values.items())})
                for label,ix in [('sp-a',(0,1,3)),('sp-b',(6,7,9)),('tm-a',(2,4,5)),('tm-b',(8,10,11)),('all',range(12))]:
                    values['norm-'+label]=sum(nc(j,'flux'+str(i))**2 for i in ix)
                for name,v in values.items():
                    record(f'{j}-conditional-{bit}-{name}',rhat(sel*(v-v[sel].mean())/sel.mean()))
        for i in range(6):
            assert np.all(col('wind'+str(i))+1e-10>=col('global_sq'+str(i)))
            assert np.all(col('global_sq'+str(i))+1e-10>=(col('global'+str(i)))**2)
        assert np.allclose(col('global_norm2'),sum(col('global_sq'+str(i)) for i in range(6)),rtol=1e-9,atol=1e-10)
    tw_min=10**20;tw_states=10**20
    for j in range(N+1):
        for k in range(6):
            tw=nc(j,'twist'+str(k))
            assert np.isin(tw,np.arange(5)).all()
            for h in (1,2):
                phase=2*np.pi*h*tw/5
                record(f'{j}-twist{k}-sin{h}',rhat(np.sin(phase)))
                record(f'{j}-twist{k}-cos{h}',rhat(np.cos(phase)))
    for bit in (0,1):
        mask=(flags==bit);frac=mask.mean();top_min=min(top_min,int(mask.sum(axis=1).min()))
        vals={}
        keys=['energy',*(f'plane{i}' for i in range(12)),*(f'flux{i}' for i in range(12))]
        if target!='control':
            keys+=['plaquette',*(f'poly{i}' for i in range(4)),*(f'{k}{i}' for k in ('wind','global','global_sq') for i in range(6)),'global_norm2',
                   *(f'{letter}{lag}' for letter in 'CXB' for lag in range((s if bit else s//2)+1))]
        for key in keys:
            a=col(key);mu=float(a[mask].mean());influence=mask*(a-mu)/frac
            vals[key]=[mu,error(influence)]
            if not (key[0] in 'CXB' and key[1:].isdigit() and int(key[1:])>4):
                record(f'end-{bit}-{key}',rhat(influence))
            if key.startswith(('plane','flux')):
                a=a*a;record(f'end-{bit}-{key}-squared',rhat(mask*(a-a[mask].mean())/frac))
        for i in range(12):
            for c in range(starts):
                moves=min(moves,int(np.count_nonzero(np.diff(col('plane'+str(i))[c,mask[c]]))))
        if target!='control':
            def quantity(name,a):
                mu=float(a[mask].mean())
                vals[name]=[mu,error(mask*(a-mu)/frac)]
            y=math.exp(-2*math.asinh(math.sin(math.pi/8)))
            quantity('native_variance',col('C3')-2*y*col('C2')+y*y*col('C1'))
            for en in ('0.75','0.77870','0.80','0.85','0.90','0.95','1.00','log3','1.13','1.22','log4'):
                h=1/3 if en=='log3' else (.25 if en=='log4' else math.exp(-float(en)))
                quantity('G'+en,col('C3')-h*h*col('C1'))
                for tag in ('0.85','0.90','0.95'):
                    a=float(tag)
                    quantity('H'+en+'_'+tag,(col('C3')-2*a*h*col('C2')+(a*h)**2*col('C1'))/(1-a*a))
        all_t=[col('twist'+str(k)) for k in range(6)]
        for k in range(3 if bit else 6):
            charge=(all_t[k]+all_t[k+3])%5 if bit else all_t[k]
            for residue in range(5):
                a=(charge==residue);mu=float(a[mask].mean())
                vals[f'twist{k}_residue{residue}']=[mu,error(mask*(a-mu)/frac)]
                record(f'end-{bit}-tw{k}-res{residue}',rhat(mask*(a-mu)/frac))
            for c in range(starts):
                x=charge[c,mask[c]]
                tw_min=min(tw_min,int(np.count_nonzero(np.diff(x))))
                tw_states=min(tw_states,len(np.unique(x)))
        feature[str(bit)]=vals
    passes=(worst['value']<=1.10 and min(roundtrips)>=4 and edge_lower>=.15
            and tw_min>=8 and tw_states>=3 and moves>=8 and top_min>=64 and z<=3 and physical and allc['lower_P']<1)
    if target=='control':
        # Thin singleton spatial directions have deterministically zero winding.
        exact=float(neutral_exact())
        passes=(min(roundtrips)>=4 and edge_lower>=.15 and top_min>=64 and z<=3 and physical
                and abs(allc['logP']-math.log(exact))<=.015+5*allc['SE_logP'])
    t=topology(F,nf,flags,target=='control',odds,cohort,error,rhat,float(neutral_exact()))
    tr=transport(F,nf,warm,nd,target!='control')
    passes=passes and t['accepted'] and (target=='control' or (tr['accepted'] and node_cond_min>=4))
    direct_stride=allc
    stride_cohorts=coh;stride_z=z
    coh=t['virtual']['cohorts'];z=t['virtual']['cohort_z']
    allc=t['virtual']['pooled']
    purity_ok=min(allc['lower_P'],t['direct']['pooled']['lower_P'],direct_stride['lower_P'])>.5
    return {'target':target,'ensemble':'center-neutral-heated-s8','accepted':bool(passes),'qualifies':bool(passes and purity_ok),
            'fast_topology':t,'walker_transport':tr,'min_per_node_conditional_count':None if target=='control' else node_cond_min,'stride_direct':direct_stride,'stride_cohorts':stride_cohorts,'stride_cohort_z':stride_z,
            'pooled':allc,'cohorts':coh,'cohort_z':z,'physical':bool(physical),'rhat':worst,'rhat_fields':rhat_fields,'conditional_node_counts':conditional_counts,
            'conditional_physical_counts':{str(v):(flags==v).sum(axis=1).tolist() for v in (0,1)},
            'exchange_accepted_counts_by_edge':{str(j):col(f'a{j}')[:,-1].astype(int).tolist() for j in range(N)},'exchange_attempts':last+1,
            'min_edge_acceptance':edge_lower,'full_round_trips':roundtrips,'half_trips':trips,
            'min_topology_count':top_min,'min_twist_changes':tw_min,'min_distinct_twists':tw_states,'min_conditional_plane_changes':moves,'conditional':feature}


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('target',choices=SETTINGS);ap.add_argument('raw',type=Path)
    args=ap.parse_args()
    print(json.dumps(check(args.target,args.raw),indent=2,allow_nan=False))
