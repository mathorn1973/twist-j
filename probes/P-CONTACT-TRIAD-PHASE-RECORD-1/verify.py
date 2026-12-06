"""Prospective exact gate in the basis 1,j,j^2,j^3 with j^4=-1-j-j^2-j^3."""
from itertools import product


def plus(a,b): return tuple(x+y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
def minus(a,b): return plus(a,neg(b))
def scale(n,a): return tuple(n*x for x in a)
def integer(n): return (n,0,0,0)


def times(a,b):
    # First perform multiplication modulo j^5=1, then eliminate j^4.
    c=[0]*5
    for i,x in enumerate(a):
        for k,y in enumerate(b):
            c[(i+k)%5]+=x*y
    return tuple(c[i]-c[4] for i in range(4))


def conjugate(a):
    c=[0]*5
    for i,x in enumerate(a): c[-i%5]=x
    return tuple(c[i]-c[4] for i in range(4))


one=integer(1)
rho=(0,0,1,0)
J=plus(one,rho)
inverse_J=(0,-1,-1,0)
phases=[one]
for k in range(4): phases.append(times(phases[-1],rho))


def gate(state,i,j,back=False):
    a,b=state[i],state[j]
    difference=minus(a,b)
    if any(v%2 for v in difference): return 1
    s=tuple(x//2 for x in plus(a,b))
    h=tuple(x//2 for x in difference)
    h=times(phases[4] if back else rho,h)
    state[i],state[j]=plus(s,h),minus(s,h)
    return 0


def accounts(state):
    total=integer(0); energy=integer(0)
    for a in state:
        total=plus(total,a)
        energy=plus(energy,times(a,conjugate(a)))
    return total,energy


def rhythm(e,r):
    state=[plus(e,r),minus(e,r),e]
    initial=state[:]; observations=[]; deep=[]
    for t in range(20000):
        if state[2]==e and minus(state[0],e) in [times(x,r) for x in phases]:
            deep.append((t,state[0]))
        observations.append(gate(state,0,1)+gate(state,1,2))
        if state==initial:break
    else: raise AssertionError('first return beyond gate fixture cap')
    n=len(observations)
    p=next(k for k in range(1,n+1) if n%k==0 and observations==observations[:k]*(n//k))
    return n,p,sum(observations[:p]),deep


def prepare(e,primitive,depth,k,labels):
    payload=scale(2**depth,primitive)
    residue=primitive
    for _ in range(depth):residue=times(J,residue)
    targets=[times(z,residue) for z in phases]
    original=plus(e,times(payload,phases[k]))
    row=[original]+[e]*depth
    for i in labels:
        offset=targets[i]
        row.append(plus(e,plus(offset,scale(2,times(inverse_J,offset)))))
    row.append(e)
    steps=[(0,a) for a in range(1,depth+1)]
    steps.extend((0,depth+1+i) for i in range(len(labels)))
    steps.append((0,len(row)-1))
    steps.extend((0,a) for a in range(depth,0,-1) for _ in range(4))
    return row,steps,targets


def test_record(e,u,d,k,labels):
    initial,steps,target=prepare(e,u,d,k,labels)
    row=initial[:]; before=accounts(row)
    for i,j in steps:gate(row,i,j)
    if k in labels:
        delta=times(minus(one,rho),times(inverse_J,target[k]))
    else: delta=integer(0)
    assert row[:d+1]==initial[:d+1] and row[-1]==plus(e,delta)
    for i,label in enumerate(labels):
        change=delta if label==k else integer(0)
        assert row[d+1+i]==minus(initial[d+1+i],change)
    assert accounts(row)==before
    for i,j in reversed(steps):gate(row,i,j,back=True)
    assert row==initial
    return plus(e,delta)


def shared_branches():
    # Compare genuinely different circuits, centers, phases, arbitrary ready ancillas
    # and disjoint parallel matchings. Every branch agrees through depth d.
    schedules=(
        (((0,1),(2,3)),((0,2),(1,4)),((2,4),(1,3)),((0,1),(3,4))),
        (((0,4),(1,2)),((0,3),(2,4)),((1,4),(0,2)),((0,4),(1,3))),
    )
    count=0
    for d,primitive,which in product(range(1,5),((1,-1,0,1),(0,1,1,-1)),schedules):
        center=(2,-3,1,4); aux=[integer(0),(1,2,-1,3),center,(-2,1,0,-1)]
        rows=[[plus(center,times(z,scale(2**d,primitive)))]+aux for z in phases]
        for t,layer in enumerate(which[:d],1):
            flags=[[gate(row,i,j) for i,j in layer] for row in rows]
            assert all(f==flags[0] for f in flags)
            divisor=2**(d-t)
            assert all(all(x%divisor==0 for x in minus(a,b)) for row in rows for a,b in zip(row,rows[0]))
        count+=1
    return count


if __name__=='__main__':
    assert times(inverse_J,J)==one and len(set(tuple(x%2 for x in p) for p in phases))==5
    assert times(phases[-1],rho)==one
    gs=0
    for u in ((1,1,0,-2),(0,-1,2,1),(-3,0,2,1)):
        for d in range(4):
            e=(2,-3,1,0);r=scale(2**d,u); A=(4**(d+1)-1)//3
            length,period,count,marks=rhythm(e,r)
            assert (length,period,count)==(5*A,A,4**d)
            assert marks==[(k*A,plus(e,times(phases[k],r))) for k in range(5)]
            gs+=1
    print('G1 full orbits, least refusal periods and five marked states:',gs)
    fixtures=0
    for e,u,d,labels in product(((0,2,1,-1),(7,0,-1,3)),((1,2,1,0),(-3,0,2,4),(0,1,1,1)),range(6),
                                ((0,1,2,3,4),(3,0,2,4,1),(2,4,1,0))):
        outputs=[test_record(e,u,d,k,labels) for k in range(5)]
        assert len(set(outputs))==5
        fixtures+=5
    print('G2 common-port writes, source restoration, full accounts and joint inverse:',fixtures)
    print('G3 common-branch depth comparisons on parallel circuits:',shared_branches())
    print('All gates use the integral contact. The registered schedule and phase templates are resources.')
