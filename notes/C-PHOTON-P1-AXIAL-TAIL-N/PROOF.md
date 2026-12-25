# Fixed-W axial defect tails and the exact midpoint remainder

**Item:** C-PHOTON-P1-AXIAL-TAIL-N  
**Issue:** #1133  
**Author:** A. M. Thorn  
**Owner:** ChatGPT-photon-axial-tail-20260921  
**Date:** 21 September 2026  
**Line:** PUBLIC, NON-CANONICAL; no authority  
**Status:** candidate-T written finite-volume mathematics. The exact finite audit passes, but no independent proof review or Canon acceptance is claimed.

## 0. Result and hard boundary

For the actual fixed W measure on every even periodic L^4 lattice, L>=4, this note proves a nonlocal bound without assuming clustering or a thermodynamic limit. It concerns the trace of the differentiated defect covariance **after summing the other three coordinates**:

    0 <= -D_L(t) <= 24 a_L / [(t-1)t(t+1)],   2<=t<=L/2.

The corresponding unweighted remote tail is at most 24 a_L/[R(R+1)]. This is not a bound on the sum of absolute values before the spatial sum, nor on the full matrix kernels.

There is also an exact full-torus signed second-moment identity:

    mathfrak M_full,L = -24 a_L + 24 L b_L(L/2).

Thus its contact-corrected moment estimator is exactly L b_L(L/2), a macroscopic plane correlation. Both this estimator and every nonzero finite axis coefficient have an explicit strictly positive lower bound

    f_L = 2^(1-15L^4) / 5^(3L^3).

This floor degenerates to zero with L. It does **not** prove a strictly positive infinite-volume P1 margin. The new inverse-cubic bound also does not prove uniform weighted-tail tightness; an exact scalar-mixture control below shows the inference failure. No fixed-W positive continuum residue or full P2 moment theorem is claimed.

The fixed action, score, all periodic sectors, full even-volume prescription, electric sign, original P1 certificate and later ordered limits are unchanged. S1-B is not adopted. No q_min substitution is made. All results are mathematical statements within the already selected finite L6 measure, not a new physical lift.

## 1. Fixed finite objects

Let L>=4 be even and sum all link configurations A in C^1((Z/LZ)^4;F_5), with the original plaquette weight

    W(f)=2+zeta_5^f+zeta_5^(-f)
        =(4,phi^2,phi^-2,phi^-2,phi^2)_f,
    phi=(1+sqrt(5))/2,
    X=kappa G,  kappa=tan(pi/5),  kappa^2=5-2sqrt(5),
    G=(0,1,2+sqrt(5),-2-sqrt(5),-1).

Use the oriented cell-centred conventions of the #1104 S1-S7 attachment. Charge conjugation makes every score expectation zero. The inherited contact identity is

    K_L+Q_L=a_L I_6,       0<=K_L,Q_L<=a_L I_6,
    K_L=C_hat_n,          Q_L=kappa^2 C_hat_G,
    a_L=(1+E X_p^2)/2=1-E n_p^2.                         (1.1)

Here n is the character two-chain, n_p in {0,+1,-1}, with partial n divisible by five, not necessarily zero. To recall the finite proof, the bandlimited source W(theta+eta) gives Z(eta)/Z(0)=E_n exp(i<n,eta>). Differentiating log Z twice gives Cov(X)+Cov(n)=diag((1+E X_p^2)/2). Hypercubic symmetry supplies one common diagonal a_L. Positivity of both covariances yields (1.1). No infrared theorem is used.

Retain the two derived covariance tensors

    A_L=E_1^* K_L E_1=25 S_j,L,
    B_L=E_2 Q_L E_2^*=S_rho,L.                          (1.2)

They act on one-forms and three-forms respectively. In this note the symbol B_L in (1.2) is not the magnetic field insertion, which is written mathcal B. Put

    H_L(x)=tr A_L(x)+tr B_L(x),
    D_L(t)=sum_(spatial x) H_L(t,spatial x).             (1.3)

Traces involve equal cell types, so their physical displacements are integer lattice vectors. All spatial sums here are finite, with their signs retained. We will never identify |sum_x H_L(t,x)| with sum_x |H_L(t,x)|.

For one electric-oriented and one magnetic-oriented component define raw plane covariances

    c_E,L(t)=sum_(spatial x) C^L_(01,01)(t,spatial x),
    c_B,L(t)=sum_(spatial x) C^L_(23,23)(t,spatial x),
    b_L(t)=kappa^2[c_B,L(t)-c_E,L(t)],  1<=t<L.          (1.4)

The t=0 raw contacts remain separate. When later setting b_L(0)=0 for a cyclic algebra calculation, this is an auxiliary convention, not deletion or redefinition of a raw covariance.

## 2. Exact finite thermal positivity

Use the actual spatial L^3 transfer from #1104. On the counting Hilbert space of spatial links,

    mathbb T=M mathcal L M,     M=sqrt(h),
    h=product_(spatial plaquettes) W,
    mathcal L=K_convolution P_g,
    T=mathbb T/Lambda,
    Z_T=tr T^L.

The one-link Fourier eigenvalues are (10,5,0,0,5), and P_g is the complete gauge average. Thus T is positive semidefinite. Its positive support is M times the span of allowed ternary divergence-free-mod-five characters. Inverses below act only on that support. The periodic L^4 expectation is the trace with T^L; no fixed-spatial-volume ground-state limit is taken.

Let mathcal B be the compressed multiplication by the spatial score. Let D_e be the temporal insertion with one W replaced by WG, normalized by the same Lambda. The fixed source identities give

    D_e^*=-D_e,     D_e=Pi D_e Pi,
    mathcal E_e=-i T_+^(-1/2) D_e T_+^(-1/2),
    D_e=i T_+^(1/2) mathcal E_e T_+^(1/2).              (2.1)

These facts follow from the Fourier coefficients of WG, which vanish on the same forbidden +/-2 charges as W. The physical electric insertion mathcal E_e is Hermitian. Use plane-normalized sums L^(-3/2) sum_x of the insertions and write bars over them. Translation invariance converts their two-point expectations into (1.4).

For 1<=t<L the exact finite trace formulas are

    c_B,L(t)=tr[bar B T^t bar B T^(L-t)]/Z_T >=0,
    c_E,L(t)=tr[bar D T^(t-1) bar D T^(L-t-1)]/Z_T
            =-tr[bar E T^t bar E T^(L-t)]/Z_T <=0.      (2.2)

The t-1 and L-t-1 powers record insertions between adjacent slices. Substituting (2.1) and cycling the trace proves the second equality, including its minus sign. At the endpoints t=1 or L-1 the zero powers cause no null-space problem because D is support-compatible. For magnetic insertions both intervening powers are positive, so compression to the positive support changes nothing. All actual means vanish by charge conjugation; (2.2) is the connected covariance used here.

In a positive-transfer eigenbasis, the trace of O T^t O T^(L-t) for Hermitian O is sum_(i,j) |O_ij|^2 lambda_j^t lambda_i^(L-t). Pair i,j and order lambda_i>=lambda_j>0. With r=lambda_j/lambda_i, the combined term is a positive multiple of r^t+r^(L-t). Diagonal terms use r=1 with half their coefficient. Therefore one finite positive measure nu_L on (0,1] satisfies

    boxed:
    b_L(t)=integral_(0,1] [r^t+r^(L-t)] dnu_L(r).        (2.3)

It includes all thermal pairs, all degeneracies and all surviving transfer sectors. It is not a single-excitation or ground-state approximation. Its ratios r must not be confused with an independently established infinite-volume mass spectrum.

Consequently b_L(t)>=0, b_L(t)=b_L(L-t), and b_L is nonincreasing from 1 to L/2 and convex in the interior. Its minimum is b_L(L/2).

## 3. Every finite axis coefficient is nonnegative

For q=2pi k/L define the actual finite axis diagnostic

    Delta_L(q)=Q^L_(01,01)(q e_0)-Q^L_(23,23)(q e_0).

At zero momentum hypercubic symmetry equates the six diagonal covariances, so Delta_L(0)=0. Subtracting this exact zero-frequency identity from the Fourier sum cancels only the unchanged t=0 contact. It gives

    boxed:
    Delta_L(q)=sum_(t=1)^(L-1) [1-cos(qt)] b_L(t)>=0.  (3.1)

CONTACT gives Delta_L(q)<=a_L. Averaging over all L frequencies, using sum_k cos(2pi kt/L)=0 for 1<=t<L, proves

    s_L:=sum_(t=1)^(L-1) b_L(t)
          <= a_L (L-1)/L.                             (3.2)

This is an actual, volume-uniform bound on the complete separated plane sum. It does not assert absolute spatial summability before summing the planes.

Section 7 proves strict positivity in finite volume. Even strict positivity at every nonzero finite axis frequency is not a sufficient phase diagnostic: its lower margin may vanish. Existing finite-data protocols are not changed by this observation.

## 4. Nonlocal defect sign and an evaluated inverse-cubic envelope

At axis momentum the exact exterior maps have three identical nonzero singular values sqrt(lambda(q)), with lambda(q)=2-2cos(q). Spatial coordinate permutations equate the three electric diagonals and the three magnetic diagonals. Equations (1.1)-(1.2) therefore give

    D_hat_L(q)=3 lambda(q)[a_L-Delta_L(q)].             (4.1)

No off-axis rotational restoration is invoked. Define the auxiliary cyclic sequence

    g_L(0)=a_L-s_L,
    g_L(t)=b_L(t),  1<=t<L.

Then sum_t g_L(t)=a_L and g_L>=0 by (3.2). Fourier inversion of (4.1) yields

    D_L(t)=3[2g_L(t)-g_L(t-1)-g_L(t+1)].              (4.2)

For 2<=t<=L-2 no t=0 contact enters. By (2.3),

    -D_L(t)=3 integral ((1-r)^2/r)
                         [r^t+r^(L-t)] dnu_L(r)>=0.   (4.3)

For 0<r<1 put s=1-r. The total mass of the scalar profile is

    S_L(r)=sum_(u=1)^(L-1) [r^u+r^(L-u)]
          =2r(1-r^(L-1))/(1-r).

For 2<=t<=L/2 its ratio in (4.3) is

    ((1-r)^2/r)[r^t+r^(L-t)]/S_L(r)
       =s^3[r^(t-2)+r^(L-t-2)]/[2(1-r^(L-1))].        (4.4)

Because L>=2t, the bracket is at most 2r^(t-2). Bernoulli's inequality applied to (1-s)^(-(L-1)) gives

    1/(1-r^(L-1)) <= 1+1/[(L-1)s].

Two terms in the binomial expansions (r+s)^(t+1)=1 and (r+s)^t=1 give

    s^3 r^(t-2)<=1/binom(t+1,3),
    s^2 r^(t-2)<=1/binom(t,2).

Thus (4.4) is at most

    6/[(t+1)t(t-1)] + 2/[(L-1)t(t-1)]
       <=8/[(t-1)t(t+1)].

The r=1 component has zero numerator in (4.3) and is handled separately. Integrate this inequality and use s_L<=a_L. The result is

    boxed:
    0<=-D_L(t)<=24a_L/[(t-1)t(t+1)],  2<=t<=L/2.       (4.5)

For d_L(t)=min(t,L-t) and any integer 1<=R<L/2, reflect the bound and use

    sum_(t=R+1)^infinity 1/[(t-1)t(t+1)]
       =1/[2R(R+1)].

This proves the evaluated unweighted tail

    boxed:
    sum_(d_L(t)>R) |D_L(t)| <=24a_L/[R(R+1)].          (4.6)

Either a_L<=1 from CONTACT or the analytic actual-W bound a_L<=602/603 from #1132 gives a completely numerical constant. The latter replaces 24a_L by 14448/603. No clustering premise has been added.

## 5. The whole finite signed moment is a midpoint remainder

Use minimum-image integer displacement in every coordinate and put

    mathfrak M_full,L=sum_x |x|_L^2 H_L(x).

Since H_L is the trace of covariant one-form and three-form kernels, it is invariant under hypercubic coordinate permutations. Therefore

    mathfrak M_full,L=4 sum_(t=0)^(L-1) d_L(t)^2 D_L(t). (5.1)

This equality is about the complete finite signed sum, not absolute values. For w(t)=d_L(t)^2 the cyclic Laplacian is exactly

    2w(t)-w(t-1)-w(t+1)=-2+2L 1_{t=L/2}.             (5.2)

In particular the antipodal seam is not the ordinary second difference of a nonperiodic quadratic. The cyclic Laplacian is self-adjoint for the finite counting pairing. Using (4.2), (5.1), (5.2) and sum g_L=a_L proves

    boxed:
    mathfrak M_full,L=-24a_L+24L b_L(L/2).             (5.3)

Define the finite moment estimator only as

    Delta_L^mom:=a_L+mathfrak M_full,L/24=L b_L(L/2).   (5.4)

Since b_L(L/2)<=s_L/(L-1), (3.2) gives

    0<=Delta_L^mom<=a_L.                              (5.5)

The local contact cancels exactly in (5.4). Improving only a local lower bound cannot establish a uniform positive value of this midpoint remainder. The relation to an infinite-volume Delta still requires the appropriate limit and weighted-tail estimates. It is not supplied by (5.3).

## 6. A bounded second moment is not a tight weighted tail

There is a further actual finite plane-summed bound:

    boxed:
    sum_(d_L(t)>=2) d_L(t)^2 |D_L(t)|<=12a_L.          (6.1)

Indeed the signed directional moment is -6a_L+6L b_L(L/2), while D_L(t)<=0 away from 0,+/-1. Also D_L(1)=3[2b_L(1)-a_L+s_L-b_L(2)]. Removing the two distance-one terms gives the left side of (6.1) as

    6[s_L+2b_L(1)-b_L(2)-L b_L(L/2)]<=12s_L<=12a_L.

Here 2b_L(1)<=s_L. The same formula is valid at L=4, where the midpoint occurs once.

Neither (4.6) nor (6.1) says that the weighted tail beyond R tends to zero uniformly in L. Moreover both are bounds after spatial summation. They are not the full-space norm tails needed by #1130 or the mixed-kernel P2 theorem.

## 7. A strict actual finite lower floor, with its degeneration retained

We now use the positive transfer support quantitatively. Let e=3L^3 be the number of spatial links; there are also e spatial plaquettes. The exact weights satisfy

    1/4 < min W=phi^-2,       max W=4.

On the allowed character space the positive eigenvalues of mathcal L are products of 5 and 10, hence lie in [5^e,10^e]. The nonzero spectrum of M mathcal L M equals that of mathcal L^(1/2) h mathcal L^(1/2) on this space. Since 4^(-e)<=h<=4^e, the least positive normalized transfer eigenvalue obeys

    tau_L:=lambda_min(T_+) >=32^(-e)=2^(-15L^3).       (7.1)

The positive-support dimension d is at most 5^e, and Z_T=tr T^L<=d.

The same unitary on the positive support identifies every kappa mathcal E_e with the diagonal ternary electric label -r_e. One straight spatial winding loop in direction i and its negative are allowed: both are exactly integer-divergence-free, hence also divergence-free modulo five. They give sum_x r_i(x)=+/-L. Consequently the plane-normalized electric insertion has at least the two eigenvalues +/-1/(kappa sqrt(L)), so

    tr bar E_i^2 >=2/(kappa^2 L).                     (7.2)

No winding sector is dropped from the fixed measure. In a T_+ eigenbasis every pair weight lambda_i^(L-t)lambda_j^t is at least tau_L^L. Equations (2.2), (7.1)-(7.2) therefore imply for every 1<=t<L

    b_L(t)>=kappa^2 tau_L^L tr bar E_i^2/Z_T
           >=2 tau_L^L/(L d).                         (7.3)

For nonzero allowed q, sum_(t=1)^(L-1)[1-cos(qt)]=L. Combining (3.1), (5.4) and (7.3) proves

    boxed:
    f_L:=2^(1-15L^4)/5^(3L^3)
       <=Delta_L^mom<=a_L,
    f_L<=Delta_L(q)<=a_L,  q=2pi k/L, k not 0 mod L.   (7.4)

These are actual evaluated bounds for the specified measure in all finite volumes. They do not rely on a spectral-gap assumption or an enumerated small torus. Their lower endpoint tends to zero extremely rapidly with L. Replacing f_L by a positive constant is not justified. In particular (7.4) does not close P1.

## 8. Exact scalar controls: why the missing uniform estimate remains missing

The following are controls on the **scalar positive-mixture inference**, not Gibbs counterexamples. No claim is made that they realize the finite-alphabet measure, all of its tensor constraints, or its nonlinear identities.

Fix a=2/3. For any even L and 0<r<=1 normalize

    b(t)=(a/2)[r^t+r^(L-t)]/S_L(r),  1<=t<L,
    g(0)=a-sum b,  g(t)=b(t),  D=3 lap_cyclic g.

They satisfy positivity of b, sum b=a/2<=a(L-1)/L, and 0<=Delta(q)<=a. The inverse-cubic estimate, midpoint identity and bound (6.1) all apply.

### Weighted mass can escape to macroscopic separations

For integer R>=2 choose L=4R and r=1-1/(2R). For R<t<=2R, Bernoulli gives r^R>=1/2 and r^(2R)>=1/4. Also S_L(r)<=4R. Thus b(t)>=a/(32R). Since t^2(1-r)^2/r>=1/4, (4.3) yields

    boxed:
    sum_(t=R+1)^(2R) t^2[-D(t)]>=3a/128.              (8.1)

This lower bound does not shrink with R, although the unweighted tail bound (4.6) does. Hence the derived scalar bounds alone cannot establish uniform second-moment tail tightness. This is not a falsification of a fixed-W tail theorem that uses additional model information.

### Strict finite positivity does not decide the limiting margin

For fixed r=1/2 the same normalization gives

    0<L b(L/2)<=a L 2^(-L/2) ->0.                     (8.2)

For r=1 it instead gives

    L b(L/2)=a L/[2(L-1)] ->a/2.                      (8.3)

Both have strictly positive finite axis coefficients. These controls separate finite positivity from a uniform phase margin. They are not alternate actions adopted in place of W.

## 9. Exact disposition of the P1 attempt

The new long-distance information for the actual W measure is:

- complete signed plane-sum mass bound (3.2);
- nonpositive remote defect trace, evaluated cubic envelope and unweighted tail (4.3)-(4.6);
- uniform bound on its weighted plane-summed moment (6.1);
- the complete finite signed-moment/midpoint identity (5.3);
- strict but degenerating finite long-distance and axis lower floors (7.3)-(7.4).

The original target is still

    Delta >= a_lower+(mathfrak M_R,L-E_R,L-T_R)/24 >0.

This note supplies neither a decaying full spatial weighted-tail T_R nor a finite-volume error E_R,L strong enough to pass that inequality. It also supplies no volume-uniform positive lower bound on L b_L(L/2), and no theorem identifying that estimator with the ordered continuum coefficient without the earlier required hypotheses. Those are distinct missing assertions; none is assigned value zero or inferred from finite positivity.

P1 therefore remains OPEN. Full S1, the actual P2 hypotheses and PHOTON-MASSLESS-PHASE remain OPEN. The conditional spectral bridge #1131 remains conditional. No old falsifier, source, threshold, acceptance profile, observable, normalizing exponent, or Canon file is changed.

A genuinely stronger next estimate must control the model's collective low-transfer-energy weight, or the corresponding full signed finite-window and weighted-tail error. The midpoint identity shows exactly where that missing macroscopic contribution sits. The scalar bounds here do not decide its nonzero limit.

## 10. Exact audit and provenance

The complete audit was frozen as Git blob `afbd28c3389f3502fa94a3c626bab429552e5077`, read back, and pinned publicly in #1133 comment `5766921427` before execution. Audit SHA-256: `cf4ce19d5de616a76afe53459a758ae55ae281f2f202b9f1731fc900fa8f37c9`; 8905 bytes, 215 lines.

Command: `python3 -I -S audit.py`. Actual environment: Linux, x86_64, Python 3.13.5. Exit 0, empty stderr. All five groups pass: 63 finite thermal trace cases; 57 cyclic profiles; 3720 scalar inequality cases; exact W/electric Fourier support and winding-floor checks; rational soft-mode and finite-positivity controls. Stdout: 483 bytes; SHA-256 `3d1015c958c762f09704b22a685b47c517e2d06a331381f3ce7edff808131ded`.

This is one same-agent finite exact algebra audit, not an independent confirmation, selected-Gibbs simulation, all-volume enumeration, formal public P-probe or two-architecture gate. The written derivation, not finite test coverage, supports the universal finite-L statements. It awaits independent review.

Sources retained at their actual status:

- Public authority: `STATUS.md`, main/tag `11b66d4755a697031157f0e10dc1898a7d5b6379`, content `b89b0c80bb5cebddade567f31a979aaf42f1d9dd`, Public Canon v91. Existing successful two-architecture main check and full tag activation readback were verified; no new local full repository replay is claimed.
- Fixed measure, centres, transfer, support and common electric unitary: PR #1104, commit `87ccd4b80575143ba1d3418171a7171c6e7d82e4`, `notes/C-PHOTON-POLE-S1-S7-N/S1-S7.md` and `TRANSFER.md`.
- CONTACT: `notes/canon/PHOTON-BORN-CURRENT-OBSERVABLE-LEMMA.md`, sections 2-4.
- Derived tensors and later conditional limits: #1126, #1130, #1131. No unproved decay input is consumed for the finite results here.
- Optional analytic a_L upper bound: #1132 proof blob `af85477805a67d33d5d1e43f550c2c39e889f589`, section 5. Its lower-bound enumeration is not needed for this proof.
- Continuation handoff: #1128 / PR #1129, commit `caa8d24ba12fdcc30d5be50aca6a98044fe22403`.

Original new text: Apache-2.0.
