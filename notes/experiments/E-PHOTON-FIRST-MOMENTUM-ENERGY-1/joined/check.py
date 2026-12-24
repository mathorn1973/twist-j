"""Synthetic controls for the labeled three-arm route and duplicate native importance component."""
import numpy as np
from analysis import paths,mixture
# Material 0 starts on a native end, is high only on a biased window, returns
# to the other native end with one intervening hottest visit.
ids=np.array([[0,1,2],[1,0,2],[1,2,0]])
q=np.array([[0,.9,0],[0,.9,0],[0,.9,0]])
h=(q>=.75)[:,:,None]
v=np.array([[0,0,0],[0,0,0],[0,0,1]])
p=paths(ids,q,h,v,3)
assert p['joined']==1 and p['anchored']==1 and p['physical_high']==0
assert paths(ids,q,h,0*v,3)['joined']==0
bad=np.array([[0,1,2],[0,1,2],[0,1,2]])
assert paths(bad,q,h,v,3)['joined']==0
# All fixed q strata in an artificial constant-sample control have constant bias
# values. BAR returns the exact ratios; normalized importance is uniform even
# when the native component is sampled twice.
qs=np.zeros((4,2,5));qt=np.zeros_like(qs)
w,z,ov=mixture((qs,qt),8,8,18,3,640)
assert np.allclose(w,1/5) and np.allclose(ov,.5) and z[-1]==0
print('PASS same-walker labeled high, missing hot visit, disconnected high, duplicate-anchor BAR')
