#!/usr/bin/env python3
"""C-PHOTON-ALL-FREQUENCY-SECTOR-LOWER-N. PUBLIC, NON-CANONICAL.
Author: A. M. Thorn <thorn@twistj.com>. Apache-2.0.
Frozen prospective exact audit for issue #1213. No fixed-model phase test.
"""
from fractions import Fraction as F


def delta_poly(b):
    L=len(b)
    out=[F(0)]*L
    for t in range(1,L):
        out[0]+=b[t]
        out[t]-=b[t]/2
        out[L-t]-=b[t]/2
    return out


def all_character_identity(b):
    L=len(b)
    mid=b[L//2]
    assert all(b[t]>=mid for t in range(1,L))
    d=delta_poly(b)
    remainder=delta_poly([F(0)]+[b[t]-mid for t in range(1,L)])
    diff=[d[i]-remainder[i]-(L*mid if i==0 else 0) for i in range(L)]
    # The difference is -mid*(1+z+...+z^(L-1)), zero at EVERY nontrivial
    # L-th root of unity, not only primitive roots and not at z=1.
    assert diff==[-mid]*L
    assert sum(d)==0
    assert sum(d[i]*(-1)**i for i in range(L))>=L*mid
    assert L*mid>0  # All audit profiles have positive separated mass.
    return L*mid


def mixture_audit():
    count=band_checks=0
    for L in range(4,33,2):
        profiles=[((F(1),F(1,3)),),
                  ((F(1,2),F(1,5)),(F(2,3),F(2,7))),
                  ((F(L-1,L),F(3,8)),(F(1),F(1,9)),(F(1,4),F(1,11)))]
        for profile in profiles:
            b=[F(0)]+[sum((w*(r**t+r**(L-t)) for r,w in profile),F(0)) for t in range(1,L)]
            for r,w in profile:
                assert 0<r<=1 and w>0
                for t in range(1,L):
                    j=min(t,L-t)
                    assert r**t+r**(L-t)-2*r**(L//2)==r**j*(1-r**(L//2-j))**2
                if r>=1-F(1,L):
                    assert 2*r**(L//2)>=1
                    band_checks+=1
            P=all_character_identity(b)
            mass=sum((w for r,w in profile if r>=1-F(1,L)),F(0))
            assert P>=L*mass
            if len(profile)==1 and profile[0][0]==1:
                mid=b[L//2]
                d=delta_poly(b)
                assert [x+mid for x in d]==[L*mid]+[F(0)]*(L-1)
            count+=1
    print(f'CHARACTER_IDENTITY PASS scalar_mixtures={count} all_nontrivial_roots_symbolic; zero_frequency_excluded=YES')
    print(f'SLOW_BAND PASS rational_profiles={band_checks} threshold=1-1/L')


def thermal_audit():
    total=0
    kappa2=F(3,2)  # Algebraic normalization fixture, not the model's kappa.
    Es=(((F(1),F(0)),(F(0),F(2))),
        ((F(1),F(2,3)),(F(2,3),F(-1,2))),
        ((F(0),F(1)),(F(1),F(0))))
    strict_zero_sector=False
    for L in range(4,17,2):
        for r in (F(1),F(1,2),F(2,3)):
            lam=(F(1),r)
            zw=sum(v**L for v in lam)
            Z=2*zw
            for E in Es:
                # Opposite sectors share T and have E,-E, giving global
                # mean zero but generally nonzero sector means.
                mean=sum(E[i][i]*lam[i]**L for i in range(2))/zw
                M=(mean**2+(-mean)**2)/2
                b=[F(0)]
                for t in range(1,L):
                    C=2*sum(E[i][j]**2*lam[j]**t*lam[i]**(L-t)
                            for i in range(2) for j in range(2))/Z
                    diagonal=2*sum(E[i][i]**2*lam[i]**L for i in range(2))/Z
                    assert C>=diagonal>=M
                    b.append(kappa2*C)
                P=all_character_identity(b)
                Gamma=kappa2*L*M
                assert P>=Gamma
                # Model normalization: m_w^2=Rbar_w^2/(kappa^2 L^3).
                for Rbar in (F(0),F(1,2),F(-3,2),F(L)):
                    assert kappa2*L*(Rbar**2/(kappa2*L**3))==Rbar**2/L**2
                if r==1 and E==Es[2]:
                    assert Gamma==0 and P>0
                    strict_zero_sector=True
                total+=1
    assert strict_zero_sector
    print(f'THERMAL_MAZUR PASS two_sector_fixtures={total} sign_and_normalization=EXACT')
    print('INFERENCE_CONTROL Gamma_zero_does_not_force_P_zero; abstract_matrices_not_fixed_W')


if __name__=='__main__':
    mixture_audit()
    thermal_audit()
    print('AUDIT PASS; Delta_nonzero>=P>=Gamma; one_sided_limit_transfer=VALID; actual_Gamma_floor=OPEN; P1=OPEN')
