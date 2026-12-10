#!/usr/bin/env python3
"""Independent five-trace-coordinate audit of the prepared F^312 receiver.

NON-CANONICAL. Mathematical construction supplied before this implementation;
no imports from the candidate's four-coordinate engine or verifier.
All divisions are checked integer divisions. No floating-point arithmetic.
"""
from functools import lru_cache
from hashlib import sha256
from itertools import product as roster
import json

Z = (0,0,0,0,0)
O = (4,-1,-1,-1,-1)

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def muln(n,a): return tuple(n*x for x in a)
def sub(a,b): return add(a,muln(-1,b))
def root(k): return tuple(4 if i==k%5 else -1 for i in range(5))
def div(a,n):
    assert all(x%n==0 for x in a)
    out=tuple(x//n for x in a)
    assert sum(out)==0 and len({x%5 for x in out})==1
    return out
@lru_cache(maxsize=None)
def mul(a,b): return div(tuple(sum(a[i]*b[(k-i)%5] for i in range(5)) for k in range(5)),5)
def conjugate(a): return tuple(a[-i%5] for i in range(5))
@lru_cache(maxsize=None)
def h(a): return mul(a,conjugate(a))
@lru_cache(maxsize=None)
def q(a):
    n=sum(x*x for x in a)
    assert n%10==0
    return n//10
def even(a): return all(x%2==0 for x in a)
R=root(1)
J=add(O,R)
I=muln(-1,add(root(1),root(3)))
PHI=muln(-1,add(root(1),root(4)))
TH=h(J)
C=add(add(O,muln(2,R)),root(4))
D=(O,mul(J,J),mul(I,I))
FLOW=((1,-1,1,-1,1),(-1,1,1,1,-1),(1,1,-1,1,1))
assert mul(J,I)==O and q(C)==7 and h(C)==sub(muln(4,O),PHI)

@lru_cache(maxsize=None)
def pair(a,b,back=False):
    if not even(sub(a,b)): return a,b
    center=div(add(a,b),2)
    gap=mul(root(-1 if back else 1),div(sub(a,b),2))
    return add(center,gap),sub(center,gap)

@lru_cache(maxsize=None)
def contact(a,b,back=False):
    aa,bb=pair(a,b,back)
    assert pair(aa,bb,not back)==(a,b)
    assert add(a,b)==add(aa,bb)
    assert add(h(a),h(b))==add(h(aa),h(bb))
    return aa,bb,q(bb)-q(b),sub(h(bb),h(b))

@lru_cache(maxsize=None)
def collision(cell):
    a,b,c,e=cell
    md,rd=sub(a,b),sub(c,e)
    if not even(md) or not even(rd): return cell,0
    d,f=div(md,2),div(rd,2)
    cm,cr=div(add(a,b),2),div(add(c,e),2)
    tag=0
    if d!=Z and h(f)==mul(TH,h(d)):
        d,f,tag=mul(J,d),mul(I,f),1
    elif f!=Z and h(d)==mul(TH,h(f)):
        d,f,tag=mul(I,d),mul(J,f),2
    return (add(cm,d),sub(cm,d),add(cr,f),sub(cr,f)),tag

@lru_cache(maxsize=None)
def cell_account(cell):
    hh=Z
    for w in cell: hh=add(hh,h(w))
    return add(cell[0],cell[1]),add(cell[2],cell[3]),hh,sum(q(w) for w in cell)

@lru_cache(maxsize=None)
def b_contact(cell):
    out,tag=collision(cell)
    assert collision(out)[0]==cell
    assert cell_account(out)==cell_account(cell)
    return out,tag

def account(field):
    m=r=hh=Z; qq=0
    for cell in field:
        mm,rr,hhh,qqq=cell_account(cell)
        m,r,hh,qq=add(m,mm),add(r,rr),add(hh,hhh),qq+qqq
    assert hh[0]==2*qq
    return m,r,hh,qq

PAIRS=[]
for p in (0,1):
    pairs=[]
    for rail in range(4):
        if rail==3:
            pairs += [(2*x+y,2*((x+1)%4)+y,rail) for y in range(2) for x in (p,p+2)]
        else:
            pairs += [(2*x+p,2*x+1-p,rail) for x in range(4)]
    PAIRS.append(tuple(pairs))

def c_stage(field,p,back=False):
    out=[list(cell) for cell in field]
    flux=[]
    for a,b,rail in PAIRS[p]:
        aa,bb,dq,dh=contact(field[a][rail],field[b][rail],back)
        out[a][rail],out[b][rail]=aa,bb
        flux.append((a,b,rail,dq,dh))
    return tuple(tuple(cell) for cell in out),tuple(flux)

def step(field,p):
    middle,flux=c_stage(field,p)
    values=tuple(b_contact(cell) for cell in middle)
    out=tuple(v[0] for v in values)
    return out,1-p,middle,tuple(v[1] for v in values),flux

def seed(f,k,m,n):
    d=D[f]
    field=[[d,muln(-1,d),muln((-2,0,2,0)[x],O),Z] for x in range(4) for y in range(2)]
    field[0][3]=muln(2,root(k)); field[4][3]=muln(-2,root(k))
    for x,phase,supply in ((1,m,J),(3,n,I)):
        dd=mul(root(phase),d)
        field[2*x][:2]=[dd,muln(-1,dd)]
        field[2*x+1][:2]=[muln(-1,mul(supply,dd)),mul(supply,dd)]
        field[2*x][2]=field[2*x+1][2]=C if x==1 else muln(-1,C)
    return tuple(tuple(cell) for cell in field)

def sign(f,k,p): return FLOW[f][k]*(1-2*p)
def delta(f,s):
    return ((4,0) if s==1 else (0,4)) if f==0 else ((0,0) if s==1 else ((0,1) if f==1 else (1,0)))
def current(f,s): return s*60 if f==0 else ((130 if s==1 else -65) if f==1 else (390 if s==1 else -195))

def main():
    out={'status':'PASS','scope':'NON-CANONICAL prepared F312 receiver; not autonomous extraction from the unchanged old source','coordinates':'five integral trace coordinates in rho basis','inputs':[]}
    hashes=sha256(); count=0
    for f,k,p0 in roster(range(3),range(5),range(2)):
        d1,d3=delta(f,sign(f,k,p0))
        total_current=current(f,sign(f,k,p0))
        base_result=None
        for m,n in roster(range(5),repeat=2):
            field=initial=seed(f,k,m,n); p=p0
            ac=account(field)
            assert ac[0]==ac[1]==Z
            assert ac[3]==(112,202,202)[f]
            expected_h=add(muln(18,h(D[f])),add(muln(24,O),muln(4,h(C))))
            assert ac[2]==expected_h
            flux_sum=[0]*8; h_flux=[Z]*8; tag_counts=[0,0,0]
            ready_times=[]; first_full_return=None
            for tick in range(1,313):
                before=field
                field,p,middle,tags,flux=step(before,p)
                assert account(middle)==account(field)==ac
                for a,b,rail,dq,dh in flux:
                    if rail==3:
                        flux_sum[a]+=dq
                        h_flux[a]=add(h_flux[a],dh)
                    else: assert dq==0 and dh==Z
                for tag in tags: tag_counts[tag]+=1
                assert all(field[2*x+1][3]==Z for x in range(4))
                if m==n==0:
                    restored=tuple(b_contact(cell)[0] for cell in field)
                    back,_=c_stage(restored,1-p,True)
                    assert back==before
                if field==initial and p==p0 and first_full_return is None: first_full_return=tick
            assert (field,p)==(seed(f,k,(m+d1)%5,(n+d3)%5),p0)
            assert flux_sum==[total_current,0]*4
            assert h_flux==[h_flux[0],Z]*4 and h_flux[0][0]==2*total_current
            summary=[f,k,p0,m,n,d1,d3,ac[3],flux_sum,tag_counts,first_full_return]
            hashes.update(json.dumps(summary,separators=(',',':')).encode())
            if base_result is None: base_result=summary
            else: assert summary[8:]==base_result[8:]
            count+=1
        reading=add(mul(J,root(d1)),root(d3))[0]
        assert reading==(7 if sign(f,k,p0)==1 else 2)
        out['inputs'].append({'family':('1','J2','I2')[f],'k':k,'p':p0,'memory_shift':[d1,d3],'Q':base_result[7],'row0_currents':base_result[8][::2],'row1_currents':base_result[8][1::2],'H_current_five_trace':h_flux[0],'B_counts':base_result[9],'first_full_return_within_312':base_result[10],'blank_record_trace':reading})
    out.update({'input_count':count,'native_ticks':312*count,'all_intermediate_accounts':True,'primitive_inverses':True,'full_tick_inverse_blank_inputs':30*312,'summary_sha256':hashes.hexdigest(),'word_count':32,'native_time':312,'cached_pairs':contact.cache_info().currsize,'cached_cells':b_contact.cache_info().currsize})
    print(json.dumps(out,sort_keys=True,indent=2))

if __name__=='__main__': main()
