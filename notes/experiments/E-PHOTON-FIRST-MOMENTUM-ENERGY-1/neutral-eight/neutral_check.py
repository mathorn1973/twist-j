"""Replay split and doubled cylinders from primary links and direct DFT."""
import io
import subprocess
import sys
import numpy as np
from itertools import combinations


def reference(A,twists):
    # Independent dense t,z,y,x,dir convention.
    T,Z,Y,X,_=A.shape
    L=X
    axes=[3,2,1,0]
    xx=np.indices((T,Z,Y,X))
    C=np.zeros((6,T),complex)
    B=C.copy();head=[]
    action=0.
    sn=np.sin(2*np.pi*np.arange(5)/5)
    co=np.cos(2*np.pi*np.arange(5)/5)
    ta=np.tan(np.pi*np.arange(5)/5)
    ref={};noncontact=[]
    for p,(i,j) in enumerate(combinations(range(4),2)):
        angle=(A[...,i]+np.roll(A[...,j],-1,axis=axes[i])-np.roll(A[...,i],-1,axis=axes[j])-A[...,j])%5
        if j==3:
            angle=angle.copy();s=T//len(twists)
            for b,tw in enumerate(twists):
                mask=(xx[0]==(b+1)*s-1)&(xx[axes[i]]==0)
                angle[mask]=(angle[mask]-tw[i])%5
        action+=co[angle].mean()/6
        wind=np.where(angle>2,angle-5,angle).sum(axis=tuple(sorted([axes[i],axes[j]])))/5
        if j<3:assert np.array_equal(wind,wind.astype(int))
        else:assert np.all((np.rint(wind*5).astype(int)+sum(t[i] for t in twists))%5==0)
        ref['wind'+str(p)]=(wind*wind).mean();ref['global'+str(p)]=wind.mean()
        ref['global_sq'+str(p)]=wind.mean()**2
        if j<3:
            for axis,slot,sign in ((i,2*i+j-1,1),(j,2*j+i,-1)):
                e=np.exp(2j*np.pi*xx[axes[axis]]/L)
                C[slot]=sign*(e*sn[angle]).sum(axis=(1,2,3))
                B[slot]=sign*(e*ta[angle]).sum(axis=(1,2,3))
    ref['plaquette']=action
    ref['global_norm2']=sum(ref['global_sq'+str(i)] for i in range(6))
    for j in range(4):
        loop=A[...,j].sum(axis=axes[j])%5
        if len(twists)==2 and j<3:
            loop=loop.copy()
            loop[T//2:]=(loop[T//2:]+twists[0][j])%5
        ref['poly'+str(j)]=abs(np.exp(2j*np.pi*loop/5).mean())
    for lag in range(T//2+1):
        ca=np.roll(C,-lag,axis=1);ba=np.roll(B,-lag,axis=1)
        for key,val in [('C',(C.conj()*ca)),('B',B.conj()*ba),('X',(C.conj()*ba+B.conj()*ca)/2)]:
            ref[key+str(lag)]=val.real.mean()/L**3
    return ref


def test(binary):
    x=941;a=[]
    for j in range(2*3**3*4*4):
        x=(1664525*x+1013904223)&0xffffffff
        a.append((x>>16)%5)
    fields=np.array(a).reshape(2,4,3,3,3,4)
    twists=[(1,2,3),(2,3,1)]
    ra,rb=[reference(a,[tw]) for a,tw in zip(fields,twists)]
    split={k:(v+rb[k])/2 for k,v in ra.items()}
    sewn=reference(fields.reshape(8,3,3,3,4),twists)
    lines=subprocess.check_output([binary],text=True).splitlines()
    for row in lines:
        flag,name,value=row.split();target=sewn if flag=='1' else split
        assert abs(float(value)-target.get(name,0))<2e-12,(row,target)
    assert len(lines)==2*len(sewn)
    print('PASS independently reconstructed background-twisted native Fourier lags, holonomies and winding diagnostics on split and sewn fixtures')


if __name__=='__main__':
    test(sys.argv[1])
