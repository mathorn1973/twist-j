"""Replay the full and biased-only positive magnetic-sector estimates on 8^4.

A supplied fit is checked against an independent Bennett solution on integer
histograms. All branches use the union of the low, intermediate and high sectors.
"""
import argparse
import gzip
import hashlib
import json
import math
from pathlib import Path

import numpy as np


def quantized_bias(q, center):
    val=-np.minimum(640*np.square(np.minimum(q,2.)-center),900.)
    e=np.floor(val); m=np.floor(1024*np.exp2(val-e)+.5)
    return (e-10)*np.log(2.)+np.log(m)


def sigmoid(x):
    return 1/(1+np.exp(np.clip(-x,-700,700)))


def read(raw):
    h=hashlib.sha256()
    with raw.open('rb') as f:
        while (buf:=f.read(1<<20)):h.update(buf)
    with gzip.open(raw,'rt') as f:
        names=f.readline().split();cols=['block','sample','rung','g01','g02','g03','g12','g13','g23']+[f'C{d}' for d in range(5)]
        data=np.loadtxt(f,usecols=[names.index(k) for k in cols],ndmin=2)
    if not np.isfinite(data).all() or len(data)%1344:raise ValueError('Incomplete or nonfinite stream')
    x=data.reshape(64,-1,21,len(cols));blocks,batch,nr,_=x.shape
    if not (np.all(x[:,:,:,0]==np.arange(blocks)[:,None,None]) and np.all(x[:,:,:,1]==np.arange(batch)[None,:,None]) and np.all(x[:,:,:,2]==np.arange(nr)[None,None,:])):raise ValueError('Invalid stream ordering')
    g=x[:,:,:,3:9];q=np.max(np.abs(g),axis=-1).astype(int);sp=np.max(np.abs(g[:,:,:,[0,1,3]]),axis=-1);v=x[:,:,:,9:];good=sp<=16
    if np.any(np.abs(v)>v[:,:,:,:1]+2e-9):raise ValueError('Pointwise Cauchy bound on native correlator fails')
    return h.hexdigest(),q,good,v


def reconstruct(digest,q,good,v,scheme,check):
    info=json.loads(check.read_text()) if check and check.is_file() else {}
    if info and (info.get('compressed_sha256')!=digest or int(info['time'])!=8 or info.get('scheme','all')!=scheme):raise ValueError('Unpaired raw stream and reference')
    start=int(scheme=='biased');a=range(start,21);qs,idx=np.unique(q,return_inverse=True);idx=idx.reshape(q.shape)
    log_bias=np.zeros((len(qs),len(a)));offset=np.zeros(len(a));hist=np.stack([np.bincount(idx[:,:,j].ravel(),minlength=len(qs)) for j in a]);overlap=[]
    for i,j in enumerate(a):
        if j:log_bias[:,i]=quantized_bias(qs/64,j/18)
        if i==0:continue
        delta=log_bias[:,i]-log_bias[:,i-1];left=delta.min()-40;right=delta.max()+40
        for _ in range(80):
            middle=(left+right)/2
            # Evaluate both logistic tails independently. In a disconnected
            # native chain they may be of order 10^-41 on one side.
            if np.dot(hist[i-1],sigmoid(delta-middle))>np.dot(hist[i],sigmoid(middle-delta)):left=middle
            else:right=middle
        root=(left+right)/2;offset[i]=offset[i-1]+root;overlap.append(float(np.dot(hist[i-1],sigmoid(delta-root))/hist[i-1].sum()))
    if info and not np.allclose(offset,info['logZ'],rtol=1e-12,atol=1e-12):raise ValueError(f'{scheme}: independent normalizations disagree by {np.max(np.abs(offset-np.array(info["logZ"])))}')
    log_mix=log_bias-offset[None,:];peak=log_mix.max(axis=1);w=(np.exp(-peak)/np.exp(log_mix-peak[:,None]).sum(axis=1))[idx[:,:,start:]]
    direct_samples=v[:,:,0][good[:,:,0]];direct=direct_samples.mean(axis=0) if len(direct_samples) else None
    n=v[:,:,start:,:];low_mask=good[:,:,start:];bad=~low_mask;c0=n[:,:,:,0];p=w[bad].sum()/w.sum();b=(w[bad]*c0[bad]).sum()/w.sum()
    full=np.average(n.reshape(-1,5),axis=0,weights=w.ravel());low=np.average(n[low_mask],axis=0,weights=w[low_mask]);high=np.einsum('i,ij->j',w[bad],n[bad])/w.sum()
    if not np.allclose((1-p)*low+high,full,rtol=1e-11,atol=1e-13):raise ValueError('Low-complement reconstruction disagrees')
    if info and not np.allclose(full,[np.mean(info['stratified'][f'C{d}']) for d in range(5)],rtol=1e-11,atol=1e-13):raise ValueError('Reconstructed moments disagree with reference')
    omega=np.pi*np.arange(8)/4;witnesses={}
    for speed in (1.5,2.):
        e=2*math.asinh(speed*math.sin(math.pi/8));k=math.exp(-e)*math.expm1(-3*e)/math.expm1(-5*e)
        c=np.array([0.,-k,1+k,-1.,0.]);phi=np.cos(omega[:,None]*np.arange(5))@c
        witnesses[str(speed)]={'coefficient_min':float(phi.min()),'coefficient_max':float(phi.max()),'conditional_low':float(c@low),'complement_direct':float(c@high),'complement_min':float(phi.min()*b),'complement_max':float(phi.max()*b),'combined_low':float((1-p)*(c@low)+phi.min()*b),'direct_low_with_external_complement_interval':([float((1-p)*(c@direct)+z*b) for z in (phi.min(),phi.max())] if direct is not None else None),'full':float(c@full)}
    return {'source_sha256':digest,'scheme':scheme,'rows':int(w.size),'independent_logZ':offset.tolist(),'min_overlap':min(overlap),'compared_external_normalization':bool(info),'conditional_on_window_gate':True,'P_outside_low':float(p),'E_C0_outside_low':float(b),'E_C0_given_outside_low':float(b/p),'C_given_low':low.tolist(),'direct_C_given_low':(direct.tolist() if direct is not None else None),'direct_low_exposures':len(direct_samples),'C_total':full.tolist(),'witnesses':witnesses}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('raw',type=Path);p.add_argument('--all',type=Path);p.add_argument('--biased',type=Path);args=p.parse_args();data=read(args.raw);out={scheme:reconstruct(*data,scheme,getattr(args,scheme)) for scheme in ['all','biased']};print(json.dumps(out,indent=2,allow_nan=False))
