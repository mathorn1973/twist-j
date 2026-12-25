# RESULT: C-PHOTON-P1-AXIAL-TAIL-N

**Issue:** #1133  
**Author:** A. M. Thorn  
**Date:** 2026-09-21  
**Line:** PUBLIC, NON-CANONICAL; no authority  
**Status:** candidate-T written finite-volume mathematics; exact finite algebra audit PASS. No independent acceptance or Canon promotion.

## Actual fixed-measure results

The unchanged even periodic L^4 W measure, L>=4, admits the following bounds without an assumed clustering law or thermodynamic-limit existence.

For the signed plane-summed defect trace D_L(t)=sum_(spatial x) tr[A_L(t,x)+B_L(t,x)], with A=25S_j and B=S_rho,

    0 <= -D_L(t) <= 24a_L/[(t-1)t(t+1)],  2<=t<=L/2,
    sum_(d_L(t)>R) |D_L(t)| <=24a_L/[R(R+1)],  1<=R<L/2,
    sum_(d_L(t)>=2) d_L(t)^2 |D_L(t)| <=12a_L.

The first two are evaluated distance-dependent bounds, not just local constants. The inequalities hold AFTER the other three coordinates have been summed with signs. They do not bound absolute values before that summation or the complete tensor kernels. One may use a_L<=1, or the analytic a_L<=602/603 from #1132, to make the constants numerical.

For b_L(t)=kappa^2[c_B,L(t)-c_E,L(t)] at 1<=t<L, with the fixed raw score correlations and their exact electric continuation,

    b_L(t)=integral_(0,1] (r^t+r^(L-t)) dnu_L(r),  nu_L>=0,
    Delta_L(q)=sum_(t=1)^(L-1) (1-cos(qt))b_L(t).

Every finite axis coefficient is therefore nonnegative. The exact full centred finite-torus signed second moment obeys

    mathfrak M_full,L=-24a_L+24L b_L(L/2),
    Delta_L^mom:=a_L+mathfrak M_full,L/24=L b_L(L/2).

The antipodal midpoint term is indispensable. It is not discarded as a boundary error. The finite transfer support and two winding-current electric eigenvectors give the actual strict lower floor

    f_L=2^(1-15L^4)/5^(3L^3),
    f_L<=Delta_L^mom<=a_L,
    f_L<=Delta_L(q)<=a_L for every nonzero allowed axis q.

This floor tends to zero. Strict finite positivity alone does not distinguish a phase with a nonzero limiting coefficient. No existing finite-data protocol or extrapolation rule is changed.

## The requested infinite-volume P1 margin was not obtained

The new unweighted tail tends to zero uniformly, but it is NOT the weighted full-space T_R required by P1/P2. Even within the scalar positive-mixture class, a rational soft-mode control with L=4R has

    sum_(t=R+1)^(2R) t^2[-D(t)] >=3a/128.

Thus weighted mass need not be tight from the new bounds alone. This control is not asserted to realize the fixed Gibbs measure or its full nonlinear/tensor constraints.

No uniform positive lower bound on L b_L(L/2) was proved. No sufficient full spatial weighted tail T_R or decaying finite-volume error E_R,L was established for the unchanged P1 certificate

    Delta >= a_lower+(mathfrak M_R,L-E_R,L-T_R)/24 >0.

Neither error is set to zero. The finite moment estimator is not identified with the ordered continuum coefficient without the earlier limit hypotheses. P1, actual P2, full S1 and PHOTON-MASSLESS-PHASE remain OPEN. S1-B is not adopted. The conditional spectral bridge #1131 is not promoted.

## Proof and audit custody

Proof:
- file: PROOF.md
- Git blob: 5b17dd1c5fd414eaee108844954b7705efb4a625
- SHA-256: e52e3a5036ff50bea7c09a3f817283eb76f3509ba806e73a82507400d1fd02ce
- UTF-8 bytes: 19493
- lines: 330

The local Git object hash matches the create-blob response and public proof fetch succeeded. These are integrity checks, not independent mathematical review.

Audit source, frozen and publicly read back before execution:
- file: audit.py
- Git blob: afbd28c3389f3502fa94a3c626bab429552e5077
- SHA-256: cf4ce19d5de616a76afe53459a758ae55ae281f2f202b9f1731fc900fa8f37c9
- UTF-8 bytes: 8905
- lines: 215
- pin comment: 5766921427 on #1133
- command: python3 -I -S audit.py
- arithmetic: integers and Fraction, Python standard library

Actual execution:
- platform: Linux
- architecture: x86_64
- Python: 3.13.5
- exit code: 0
- stderr: 0 bytes
- stdout: 483 bytes
- stdout SHA-256: 3d1015c958c762f09704b22a685b47c517e2d06a331381f3ce7edff808131ded
- empty stderr SHA-256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

Exact stdout:

```text
PASS 1: thermal trace, electric sign, support and time shifts (63 cases)
PASS 2: cyclic Fourier algebra, midpoint identity and nonlocal tails (57 profiles)
PASS 3: exact cubic envelope and telescoping tail constants (3720 cases)
PASS 4: W/electric Fourier support, winding current and rational finite-volume floor
PASS 5: rational soft-mode weighted-tail obstruction and finite positivity controls
ALL PASS: exact finite algebra; uniform positive P1 and full tensor tails NOT PROVED
```

The audit is one same-agent finite algebra check, not selected-Gibbs enumeration, sampling, a formal public probe, a second architecture, or blind independent confirmation. Its toy thermal traces test the algebra, not an independent phase realization. Universal finite-L conclusions rest on the written proof. No audit assertion failed.

## Repository boundary

Public custody is issue #1133 and linked Git text objects. No branch, commit, PR, merge, release, Canon, Registry, GATES, workflow or existing probe was changed. The live main/tag remains Public Canon v91 at 11b66d4755a697031157f0e10dc1898a7d5b6379. Existing main two-architecture checks and full tag activation readback supplied authority verification; no local full repository replay or new repository gate is claimed.

Original new text: Apache-2.0.
