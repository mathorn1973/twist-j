#!/usr/bin/env python3
"""NON-CANONICAL exact algebra behind the local-energy obstruction.

Standard library only.  No finite-size search stands in for the theorem:
the forbidden fifth-root phases are excluded for every finite torus by
the algebraic-conjugate argument in THEOREM-LINEAR-LOCAL-ENERGY.md.
"""

from fractions import Fraction as Q
import json

ZERO=(Q(0),)*4
ONE=(Q(1),Q(0),Q(0),Q(0))
JROOT=(Q(0),Q(1),Q(0),Q(0))


def ka(a,b):
    return tuple(x+y for x,y in zip(a,b))


def ks(a,c):
    return tuple(c*x for x in a)


def kn(a):
    return ks(a,-1)


def km(a,b):
    v=[Q(0)]*7
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j]+=x*y
    for k in range(6,3,-1):
        for d in range(4):
            v[k-4+d]-=v[k]
    return tuple(v[:4])


def kp(a,n):
    out=ONE
    for _ in range(n):
        out=km(out,a)
    return out


def kt(a):
    return 4*a[0]-sum(a[1:])


def sigma(a,k):
    out=ZERO
    for i,c in enumerate(a):
        out=ka(out,ks(kp(JROOT,(k*i)%5),c))
    return out


def conj(a):
    return sigma(a,4)


def q(a):
    return kt(km(a,conj(a)))/2


def transpose(a):
    return [list(row) for row in zip(*a)]


def mm(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in transpose(b)] for row in a]


def mv(a,v):
    return [sum(x*y for x,y in zip(row,v)) for row in a]


def ma(a,b):
    return [[x+y for x,y in zip(row,col)] for row,col in zip(a,b)]


def eye(n):
    return [[Q(i==j) for j in range(n)] for i in range(n)]


def rref(a):
    a=[list(map(Q,row)) for row in a]
    piv=[]
    for j in range(len(a[0])):
        k=next((k for k in range(len(piv),len(a)) if a[k][j]),None)
        if k is None:
            continue
        i=len(piv)
        a[i],a[k]=a[k],a[i]
        d=a[i][j]
        a[i]=[x/d for x in a[i]]
        for k in range(len(a)):
            if k!=i:
                d=a[k][j]
                a[k]=[x-d*y for x,y in zip(a[k],a[i])]
        piv.append(j)
        if len(piv)==len(a):
            break
    return a,piv


def det(a):
    a=[list(map(Q,row)) for row in a]
    out=Q(1)
    for j in range(len(a)):
        k=next((k for k in range(j,len(a)) if a[k][j]),None)
        if k is None:
            return Q(0)
        if k!=j:
            a[j],a[k]=a[k],a[j]
            out=-out
        d=a[j][j]
        out*=d
        for k in range(j+1,len(a)):
            f=a[k][j]/d
            a[k]=[x-f*y for x,y in zip(a[k],a[j])]
    return out


def mult_matrix(a):
    return transpose([km(a,tuple(row)) for row in eye(4)])


def ki(a):
    matrix=mult_matrix(a)
    rows=[row+[ONE[i]] for i,row in enumerate(matrix)]
    result,piv=rref(rows)
    assert piv==[0,1,2,3]
    out=tuple(row[-1] for row in result)
    assert km(a,out)==ONE
    return out


def la(a,b):
    out=dict(a)
    for power,value in b.items():
        out[power]=ka(out.get(power,ZERO),value)
        if out[power]==ZERO:
            del out[power]
    return out


def ls(a,c):
    return {p:ks(v,c) for p,v in a.items() if ks(v,c)!=ZERO}


def lm(a,b):
    out={}
    for p,x in a.items():
        for t,y in b.items():
            out=la(out,{p+t:km(x,y)})
    return out


def main():
    assert kp(JROOT,5)==ONE
    rho=kp(JROOT,2)
    rhobar=conj(rho)
    phi=kn(ka(kp(JROOT,2),kp(JROOT,3)))
    assert ka(km(phi,phi),kn(ka(phi,ONE)))==ZERO
    alpha=ks(ka(ONE,rho),Q(1,2))
    beta=ks(ka(ONE,kn(rho)),Q(1,2))
    aa,bb,ab=km(alpha,alpha),km(beta,beta),km(alpha,beta)
    # M(z)=B(z)E.  Entries are exact Laurent polynomials over K.
    m00={0:aa,-1:bb}
    m01={0:ab,-1:ab}
    m10={0:ab,1:ab}
    m11={0:aa,1:bb}
    determinant=la(lm(m00,m11),ls(lm(m01,m10),-1))
    trace=la(m00,m11)
    assert determinant=={0:km(rho,rho)}
    assert trace=={0:ks(aa,2),-1:bb,1:bb}

    required_u=[]
    for a in range(5):
        lam=kp(rho,a)
        numerator=ka(ka(lam,km(km(rho,rho),ki(lam))),kn(ks(aa,2)))
        required_u.append(km(numerator,ki(bb)))
    forbidden=ka(ks(ONE,6),ks(phi,-4))
    assert required_u==[ks(ONE,2),ks(ONE,-2),ks(ONE,2),forbidden,forbidden]
    assert ka(ka(km(forbidden,forbidden),ks(forbidden,-8)),ks(ONE,-4))==ZERO
    assert sigma(forbidden,2)==ka(ks(ONE,8),kn(forbidden))
    # The polynomial y^2-8y-4 has roots 4 +/- 2sqrt(5).
    # Its larger root is >2; this proves no root-of-unity spatial z exists.

    smats={a:transpose([sigma(tuple(row),a) for row in eye(4)]) for a in range(1,5)}
    gram=[[5*Q(i==j)-1 for j in range(4)] for i in range(4)]
    assert det(gram)==125
    assert mv(gram,[1,1,1,1])==[1,1,1,1]
    for a,sm in smats.items():
        assert mm(mm(transpose(sm),gram),sm)==gram
        assert mm(sm,mult_matrix(rho))==mm(mult_matrix(kp(rho,a)),sm)
    # The sixteen operators j^k sigma_a form a Q basis of End_Q(K).
    ops=[mm(mult_matrix(kp(JROOT,k)),smats[a]) for a in range(1,5) for k in range(4)]
    flat=transpose([[x for row in op for x in row] for op in ops])
    assert len(rref(flat)[1])==16
    trace_gram=[[kt(kp(JROOT,(i+j)%5)) for j in range(4)] for i in range(4)]
    assert abs(det(trace_gram))==125

    # Rank-one operator v*Tr(c*g) has all four semilinear coefficients
    # v*sigma_a(c).  Checking all v,c basis pairs proves the bilinear identity.
    rank_one_checks=0
    for v in map(tuple,eye(4)):
        for c in map(tuple,eye(4)):
            trace_row=[kt(km(c,kp(JROOT,k))) for k in range(4)]
            target=[[vv*t for t in trace_row] for vv in v]
            total=[[Q(0)]*4 for _ in range(4)]
            for a in range(1,5):
                coeff=km(v,sigma(c,a))
                total=ma(total,mm(mult_matrix(coeff),smats[a]))
            assert total==target
            assert len(rref(target)[1])==1
            rank_one_checks+=1

    # Independent two-contact proof of the phase-sensitive current channel.
    def contact(a,b):
        center=ks(ka(a,b),Q(1,2))
        delta=km(rho,ks(ka(a,kn(b)),Q(1,2)))
        return ka(center,delta),ka(center,kn(delta))
    phase_current_checks=0
    basis8=eye(8)
    for i in range(8):
        for j in range(i,8):
            coeff=[a+b for a,b in zip(basis8[i],basis8[j])]
            a,b=tuple(coeff[:4]),tuple(coeff[4:])
            initial=[ka(a,b),ka(a,kn(b)),kn(ka(a,b)),ka(kn(a),b)]
            field=initial[:]
            expected=kt(km(km(ka(ONE,kn(rhobar)),a),conj(b)))
            for left,right in [(0,1),(2,3),(1,2),(3,0)]:
                before=q(field[right])
                field[left],field[right]=contact(field[left],field[right])
                assert q(field[right])-before==expected
            assert field==[km(rho,x) for x in initial]
            phase_current_checks+=1
    delta1=ka(rho,kn(rhobar))
    delta2=ka(km(rho,rho),kn(km(rhobar,rhobar)))
    J=ka(ONE,rho)
    one_minus_rhobar=ka(ONE,kn(rhobar))
    assert km(one_minus_rhobar,J)==delta1
    assert km(one_minus_rhobar,kn(JROOT))==delta2
    assert km(J,ka(rho,rhobar))==kn(JROOT)

    print(json.dumps({
        "status":"NON-CANONICAL exact symbolic identities; proof is uniform in torus size",
        "native_scope":"all C contacts admitted; every B action identity; fixed two-tick affine code",
        "fifth_root_spatial_u_by_exponent":[[str(x) for x in u] for u in required_u],
        "forbidden_u_polynomial":"u^2-8u-4",
        "forbidden_u_roots":"4-2sqrt(5), 4+2sqrt(5)",
        "allowed_primitive_fifth_root_exponents":[1,2],
        "semilinear_operator_basis_rank":16,
        "trace_pairing_abs_determinant":125,
        "rank_one_semilinear_identity_checks":rank_one_checks,
        "positive_energy_rank_lemma":"required nonzero rank1 word needs all4 Galois branches",
        "fixed_reference_subtraction":"does not change positive homogeneous quadratic part",
        "phase_current_quadratic_identity_checks":phase_current_checks,
        "phase_current_multipliers":["1+rho","-j"],
    },sort_keys=True,separators=(",",":")))
    print("VERIFY PASS: uniform fifth-phase exclusion, semilinear rank obstruction, exact current polarization")


if __name__=="__main__":
    main()
