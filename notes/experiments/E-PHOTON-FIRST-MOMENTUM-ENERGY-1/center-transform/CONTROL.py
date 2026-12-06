"""Off-target projected control comparison against all exact thin charge sectors."""
from pathlib import Path
import sys
import numpy as np
from characters import bracket
from check import partitions


def replay(raw):
    collected=[]
    for j in range(8):
        f=raw/'control'/f'start-{j}'/'endpoint.tsv'
        with f.open() as fh:names=fh.readline().split()
        collected.append(np.loadtxt(f,usecols=[names.index('sewn')]+[names.index('twist'+str(k)) for k in range(6)],skiprows=1))
    all=np.stack(collected).astype(int);flags=all[:,:,0].astype(bool);tw=all[:,:,1:].reshape(8,-1,2,3)
    for j in (1,2):
        labels=partitions(3*j);mask=~flags if j==1 else flags
        inputs=[tw[:,:,0],tw[:,:,1]] if j==1 else [tw.sum(axis=2)%5]
        co=np.cos(np.arange(5)*2*np.pi/5);z0=labels[0,0,0];worst=0
        for a,weight in labels.items():
            val=sum(co[(n@np.array(a))%5] for n in inputs)/len(inputs)
            m,e,*_=bracket(val,mask);delta=abs(m-weight/z0)
            assert delta<=.025+5*e,(j,a,delta,e)
            if e>1e-12:worst=max(worst,delta/e)
        m,e,*_=bracket(125*sum(np.all(n==0,axis=2).astype(float) for n in inputs)/len(inputs),mask)
        assert abs(m-sum(labels.values())/z0)<=.05+5*e
        print(f'T={3*j}: all 125 center sectors passed; maximum deviation {worst:.3f} empirical SE; untwisted/full-to-neutral ratio {m:.5f} vs {sum(labels.values())/z0:.5f}')
if __name__=='__main__':replay(Path(sys.argv[1]))
