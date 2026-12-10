#!/usr/bin/env python3
"""Independent exact audit of four native-control papers and a phase reader.

NON-CANONICAL. Exploratory, result-exposed finite audit, not a preregistered
public probe. No external contact scheduling: every evolved step is H3 F.
"""
import hashlib
import itertools
import json
from pathlib import Path
import trace_h3 as a

Z,O,J,W=a.ZERO,a.ONE,a.J,a.W

def write2360(bit,first,second):
    refs=(a.sc(2,O),a.neg(J))
    r=a.sc(bit,W)
    columns=((r,refs[first],refs[second],refs[second]),
             (refs[1-first],refs[1-second],refs[1-second],a.sub(W,r)))
    f=a.blank(2,4)
    for x,c in enumerate(columns):
        for y,w in enumerate(c): f[4*x+y][2]=w
    return a.freeze(f),0

def select2360(bit,k,l):
    f=a.blank(2,4)
    for y0,c,phase in ((0,bit,k),(2,1-bit,l)):
        d=a.sc(2,a.root(2*phase))
        rows=((d,a.neg(d)),(a.add(d,O),a.add(a.neg(d),O))) if c else (
            (d,a.add(a.neg(d),O)),(a.add(d,O),a.neg(d)))
        for off,(left,right) in enumerate(rows):
            f[y0+off][3],f[4+y0+off][3]=left,right
    return a.freeze(f),0

def transfer2362(bit,side):
    f=a.blank(2,4)
    for x,r in enumerate((a.sc(bit,W),a.sc(1-bit,W))):
        f[4*x+2*side][2]=r
        f[4*x+1][2]=a.sc(2,O)
        f[4*x+3][2]=O
    return a.freeze(f),side

def control2364(bit,k,l):
    f=a.blank(2,4)
    for x,(high,phase) in enumerate(((bit,k),(1-bit,l))):
        d=a.jp(phase)
        f[4*x]=[a.neg(d),d,a.sc(high,W),Z]
        f[4*x+1]=[d,a.neg(d),a.sc(2,O),a.neg(J)]
        f[4*x+3][2]=O
    return a.freeze(f),0

def control2366(bit,k,l):
    f=a.blank(2,4)
    c=a.mul(J,a.root(1+3*bit))
    for x,phase in enumerate((k,l)):
        d=a.jp(phase)
        f[4*x]=[a.neg(d),d,Z,Z]
        f[4*x+1]=[d,a.neg(d),J,c if x==0 else a.neg(c)]
    return a.freeze(f),bit

def column_rad(field):
    return tuple(a.sumw(a.add(c[2],c[3]) for c in field[4*x:4*x+4]) for x in range(2))

def row_corr(field): return tuple(a.add(field[y][3],field[4+y][3]) for y in range(4))
def residues(field): return tuple(tuple(a.residue(w) for w in c) for c in field)

def run_old_panels():
    result={}
    write_rows=[]
    write_roster={write2360(*key) for key in itertools.product(range(2),repeat=3)}
    for key in itertools.product(range(2),repeat=3):
        field,p=initial=write2360(*key)
        inv=(column_rad(field),residues(field))
        for t in range(1,513):
            new,p,mid,tags,flags,flow=a.step(field,p)
            assert tags==(0,)*8
            assert (column_rad(new),residues(new))==inv
            field=new
            if (field,p) in write_roster: assert (field,p)==initial
            if (field,p)==initial: break
        else: raise AssertionError('WRITE failed its declared 512 ceiling')
        assert a.accounts(field)[3]==38
        write_rows.append({'input':key,'period':t})
    assert [r['period'] for r in write_rows]==[18,18,26,2,2,26,18,18]
    result['2360_WRITE']=write_rows
    for name,prep,period,ready,keys,expected_q in (
        ('2360_SELECT',select2360,10,2,itertools.product(range(2),range(5),range(5)),72),
        ('2362_TRANSFER',transfer2362,18,9,itertools.product(range(2),range(2)),25),
    ):
        rows=[]
        keys=list(keys)
        roster={prep(*key) for key in keys}
        for key in keys:
            field,p=initial=prep(*key)
            inv=row_corr(field) if name=='2360_SELECT' else column_rad(field)
            for t in range(1,period+1):
                field,p,mid,tags,flags,flow=a.step(field,p)
                assert tags==(0,)*8
                assert (row_corr(field) if name=='2360_SELECT' else column_rad(field))==inv
                assert ((field,p) in roster)==(t%ready==0)
                if t==ready:
                    target=(key[0],(key[1]+key[0])%5,(key[2]+1-key[0])%5) if name=='2360_SELECT' else (key[0],1-key[1])
                    assert (field,p)==prep(*target)
                assert ((field,p)==initial)==(t==period)
            assert a.accounts(field)[3]==expected_q
            rows.append({'input':key,'period':period,'ready':ready})
        result[name]=rows
    for name,prep,period,ready,q0 in (
        ('2364_CONTROL',control2364,450,90,47),
        ('2366_CONTROL',control2366,30,3,28),
    ):
        rows=[];gauge_checks=0
        roster={prep(bit,k,l) for bit,k,l in itertools.product(range(2),range(5),range(5))}
        for bit in (0,1):
            base_field,base_p=prep(bit,0,0)
            baseline=[]
            for t in range(period):
                out=a.step(base_field,base_p)
                baseline.append(out)
                base_field,base_p=out[:2]
            for k,l in itertools.product(range(5),repeat=2):
                field,p=initial=prep(bit,k,l)
                old_cols=column_rad(field)
                for t in range(1,period+1):
                    out=a.step(field,p)
                    field,p,mid,tags,flags,flow=out
                    base=baseline[t-1]
                    assert field==a.rotate_columns(base[0],(k,l))
                    assert mid==a.rotate_columns(base[2],(k,l))
                    assert (p,tags,flags)==(base[1],base[3],base[4])
                    assert a.radiation(field)==a.radiation(base[0])
                    assert a.radiation(mid)==a.radiation(base[2])
                    assert ((field,p) in roster)==(t%ready==0)
                    assert tuple(h for *_,h,q in flow)==tuple(h for *_,h,q in base[5])
                    gauge_checks+=1
                    if name=='2364_CONTROL': assert column_rad(field)==old_cols
                    if t==ready:
                        target=(bit,(k+2*bit)%5,(l+2*(1-bit))%5) if name=='2364_CONTROL' else (
                            1-bit,(k+(2 if bit else 4))%5,(l+(0 if bit else 4))%5)
                        assert (field,p)==prep(*target)
                    assert ((field,p)==initial)==(t==period)
                assert a.accounts(field)[3]==q0
                rows.append({'input':[bit,k,l],'period':period,'first_ready':ready})
        result[name]={'rows':rows,'full_gauge_tick_comparisons':gauge_checks,
                      'radiation_and_all_guard_histories_independent_of_k_l':True}
    return result

def phase_reader(reference,data,relay=True,receiver=None):
    f=a.blank(2,4)
    d=a.jp(data);v=a.neg(a.jp(reference))
    f[0]=[d,a.neg(d),a.sc(2,J),Z]
    f[1]=[v,v,a.sc(2,J),Z]
    if relay: f[4][3]=a.neg(a.RHO)
    if receiver is not None:
        e=a.mul(J,a.jp(receiver))
        f[4]=[e,a.neg(e),a.root(2),a.neg(a.RHO)]
        f[5]=[a.neg(e),e,Z,Z]
    return a.freeze(f),0

def run_new_readers():
    one=[];relay=[];actuator=[]
    for reference,data in itertools.product(range(5),repeat=2):
        start,p=phase_reader(reference,data,False)
        after,p,mid,tags,flags,flow=a.step(start,p)
        assert tags==tuple(int(data!=reference) if s==0 else 0 for s in range(8))
        assert after[0][3]==(a.RHO if data!=reference else Z)
        assert a.accounts(start)==(a.neg(a.sc(2,a.jp(reference))),a.sc(4,J),a.add(a.sc(4,O),a.sc(8,a.THETA)),32)
        one.append({'reference':reference,'data':data,'record_nonzero':int(data!=reference),'Q':32})
        field,p=initial=phase_reader(reference,data)
        radiation_at_2=None
        for t in range(1,31):
            field,p,mid,tags,flags,flow=a.step(field,p)
            if t==2:
                radiation_at_2=field[4][3]
                assert radiation_at_2==a.neg(a.root(1+int(data!=reference)))
            assert ((field,p)==initial)==(t==30)
        assert a.accounts(field)[3]==34
        relay.append({'reference':reference,'data':data,'Q':34,'period':30,
                      'recipient_at_2':radiation_at_2})
        for receiver in range(5):
            field,p=initial=phase_reader(reference,data,True,receiver)
            period=80 if data==reference else 110
            ready_hits=[]
            for t in range(1,period+1):
                field,p,mid,tags,flags,flow=a.step(field,p)
                if t==3:
                    assert field[4][0]==a.mul(a.mul(J,a.jp(receiver)),a.root(2 if data==reference else 1))
                apparatus_back=not p and all(field[s][r]==initial[0][s][r]
                    for s in range(8) for r in range(4) if not(s in (4,5) and r<2))
                if apparatus_back:
                    for phase in range(5):
                        e=a.mul(J,a.jp(phase))
                        if field[4][:2]==(e,a.neg(e)) and field[5][:2]==(a.neg(e),e):
                            ready_hits.append((t,phase))
                assert ((field,p)==initial)==(t==period)
            assert ready_hits==[(period,receiver)]
            assert a.accounts(field)[3]==48
            actuator.append({'reference':reference,'data':data,'receiver':receiver,
                             'Q':48,'first_ready':period,'net_receiver_shift':0,
                             'third_tick_rho_advance':2 if data==reference else 1})
    return {'native_one_tick_Q32':one,'native_two_tick_Q34':relay,
            'native_acquired_control_Q48':actuator}

def validate_source_bytes():
    p=Path(__file__).parent/'source'
    result=[]
    for item in json.loads((p/'manifest.json').read_text()):
        b=(p/item['file']).read_bytes()
        assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==item['blob']
        result.append({'file':item['file'],'commit':item['ref'],'blob':item['blob'],
                       'sha256':hashlib.sha256(b).hexdigest()})
    return result

def main():
    source=validate_source_bytes()
    old=run_old_panels()
    new=run_new_readers()
    print(json.dumps({'status':'PASS','source':source,'existing_native_families':old,
        'new_native_phase_readers':new,
        'scope':'NON-CANONICAL; native F only; prepared phase reader, no RF2352 connection',
        'distinct_native_states_evaluated':a.step.cache_info().currsize},sort_keys=True,indent=2))

if __name__=='__main__': main()
