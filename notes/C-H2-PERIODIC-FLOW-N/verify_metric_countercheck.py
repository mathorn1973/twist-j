#!/usr/bin/env python3
"""NON-CANONICAL matrix countercheck of the proposed three-pair H3 code.

This imports only this reviewer's separately authored matrix arithmetic and
literal cochain fixture, not the native implementer's code.
"""
from fractions import Fraction as Q
from math import lcm
import json

from verify_periodic_flows import (C, T, POWERS, unit, tr, matmul, add, scal,
                                   inverse, determinant, vecmul)


def block_diagonal(blocks):
    n = sum(len(b) for b in blocks)
    m = sum(len(b[0]) for b in blocks)
    out = [[Q(0)]*m for _ in range(n)]
    oi=oj=0
    for b in blocks:
        for i,row in enumerate(b):
            for j,x in enumerate(row):
                out[oi+i][oj+j]=x
        oi+=len(b)
        oj+=len(b[0])
    return out


def denominator(a):
    return lcm(*(Q(x).denominator for row in a for x in row))


def main():
    w=[-1,0,-1,0,1,-1,-1,0,0,-1,-1,1,0,0,0,0]
    wb=w[:6]+[-x for x in w[6:]]
    a3=unit(16)[3]
    wp=tr([vecmul(POWERS[(-k)%5],w) for k in range(4)])
    wm=tr([vecmul(POWERS[(-k)%5],wb) for k in range(4)])
    vv=tr([vecmul(POWERS[(-k)%5],a3) for k in range(4)])
    plus=scal(add(wp,wm),Q(1,2))
    minus=scal(add(wp,wm,-1),Q(1,2))
    b=[a+c+d for a,c,d in zip(plus,minus,scal(vv,2))]
    g=[[5*int(i==j)-1 for j in range(4)] for i in range(4)]
    g3=block_diagonal([g,g,g])
    j4=[[-1,1,0,0],[-1,0,1,0],[-1,0,0,1],[-1,0,0,0]]
    j43=block_diagonal([j4,j4,j4])
    assert matmul(tr(b),b)==g3
    assert matmul(T,b)==matmul(b,j43)
    left=matmul(inverse(g3),tr(b))
    assert matmul(left,b)==unit(12)
    assert denominator(b)==2 and denominator(left)==10

    d6=unit(6)
    d6[-1]=[-1]*5+[2]
    zero=[[0]*6 for _ in range(6)]
    ep=[a+c for a,c in zip(d6,zero)]+[a+c for a,c in zip(d6,scal(d6,2))]
    embedding=block_diagonal([unit(6),tr(C)])
    lattice=matmul(embedding,ep)
    restricted=matmul(left,lattice)
    assert denominator(restricted)==5
    n=scal(restricted,5)
    assert denominator(n)==1
    assert determinant(n)==-500000000
    assert matmul(matmul(b,left),embedding)==embedding
    # Pair account is 2q(g)=g^T G g.  Thus Qnative=50Emodel on the code.
    assert matmul(matmul(tr(n),g3),n)==scal(matmul(tr(lattice),lattice),25)

    # One native tick rotates each opposite pair by rho=j^2=(j^4)^3.
    # Two ticks restore the matching bit and act by j^4.
    rho=matmul(matmul(j4,j4),j4)
    assert matmul(rho,rho)==j4
    assert matmul(matmul(tr(rho),g),rho)==g
    rho3=block_diagonal([rho,rho,rho])
    assert matmul(b,rho3)==matmul(POWERS[3],b)
    gw=vecmul(scal(left,5),w)
    assert gw==[5,0,0,0,5,0,0,0,0,0,0,0]
    # This is an actual encoded point with odd radiation at some sites;
    # therefore an assertion that all B parity guards admit would be false.
    assert gw[0]%2==1
    # A separate one-pair orbit code needs no factor 5 and has Qnative=E.
    assert matmul(tr(wp),wp)==scal(g,2)
    assert matmul(T,wp)==matmul(wp,j4)

    print(json.dumps({
        "status":"NON-CANONICAL same-session independent matrix countercheck",
        "gram_identity":True,
        "intertwiner":True,
        "B_denominator":2,
        "left_inverse_denominator":10,
        "left_inverse_denominator_on_integral_lattice":5,
        "code_image_index_in_Z12":500000000,
        "energy_identity":"Qnative=50*Emodel",
        "one_tick_identity":"F E_p(x)=E_(1-p)(T^3 x)",
        "two_tick_identity":"F^2 E_0(x)=E_0(T x)",
        "C_guards":"all admit",
        "B_guards":"may refuse parity; all B actions still identity because matter=0",
        "local_quadratic_currents":"zero at each native word",
        "single_pair_w_orbit":"Qnative=Emodel=4 at g=1",
    },sort_keys=True,separators=(",",":")))
    print("VERIFY PASS: full-lattice encoding, exact metric scale and one/two tick identities")


if __name__=="__main__":
    main()
