# Text of issue #1133

NON-CANONICAL. Copy of <https://github.com/mathorn1973/twist-j/issues/1133>, taken on 2026-12-25.
The text below is unchanged. Bracketed lines in italics mark parts that are stored in their own file.

Title: C-PHOTON-P1-AXIAL-TAIL-N: fixed-W nonlocal defect bounds and the midpoint remainder

<!-- ===== issue body, 2026-09-21T20:13:01Z ===== -->

**PUBLIC; NON-CANONICAL incubation. No authority or phase promotion.**

Owner: A. M. Thorn / ChatGPT-photon-axial-tail-20260921.

The user requested the actual long-distance term in P1, not another local contact bound or an implication with unproved decay premises. This item attacks the spatially summed signed defect kernel of the unchanged even periodic W model, using its exact finite positive transfer. Layer: mathematics within the already selected L6 measure; no new physical lift.

## Frozen scope before scientific computation

Keep W=(4,phi^2,phi^-2,phi^-2,phi^2), X=kappa G, all even L>=4, the complete periodic link sum, the original Fourier centres and electric sign. No full-sequence or moment-tail hypothesis will be assumed for the finite results.

Define the zero-spatial-momentum plane covariances c_E,L(t),c_B,L(t) of one temporal and one spatial plaquette score. Put b_L(t)=kappa^2[c_B,L(t)-c_E,L(t)] for 1<=t<L, and retain the t=0 contacts separately.

Prospective exact results to prove and audit:
1. Positive finite transfer yields b_L(t)=integral_(0,1] (r^t+r^(L-t)) dnu_L(r)>=0, including all thermal eigenvalue pairs, not a ground-state-first limit.
2. At every allowed axis frequency, Delta_L(q)=sum_(t=1)^(L-1)(1-cos(qt))b_L(t). Thus finite axis positivity is not by itself a phase diagnostic.
3. For A=25 S_j, B=S_rho, define D_L(t)=sum_(spatial x) tr[A_L(t,x)+B_L(t,x)]. Target: 0<=-D_L(t)<=24 a_L/[(t-1)t(t+1)] for 2<=t<=L/2, and the corresponding evaluated unweighted tail <=24 a_L/[R(R+1)]. This is a bound after spatial summation, not a bound on sum_x ||A(x)|| or full tensor tails.
4. For the complete centred finite-torus signed second moment, target M_full,L=-24 a_L+24 L b_L(L/2). The midpoint term must not be dropped.
5. Establish an explicit positive finite-volume lower floor using the positive transfer support and a winding-loop electric eigenvector, while recording its degeneration with L. This must not be reported as a uniform positive P1 margin.
6. Test whether the scalar positive-mixture bounds control the weighted second-moment tail. A rational soft-mode family will be an inference control only, not a counterexample to the selected Gibbs model.

The frozen primary success criterion remains the actual infinite-volume P1 budget Delta >= a_lower+(M_R,L-E_R,L-T_R)/24 > 0 with both errors certified. Partial finite/plane bounds do not meet it.

## Audit and failure rules

No scientific code has yet run for this item. Before execution, publish and read back a complete standard-library integer/Fraction audit. Test thermal trace signs and insertion shifts, cyclic summation by parts at the midpoint, scalar-mixture decay constants, the positive finite-volume floor, and controls for omitted midpoint and wrong electric sign. An inequality failure is retained; no hidden constant or threshold adjustment. One local x86_64 audit is not independent confirmation or a public two-architecture P-probe.

Dependencies: #1104 finite transfer at 87ccd4b80575143ba1d3418171a7171c6e7d82e4; inherited CONTACT; #1126 for the definition of the derived tensors only; #1130 and #1131 for unchanged later limit obligations; #1132 for optional use of a_L<=602/603. No existing probe or production data are reused or changed.

Authority: main and canon-v91 both read back as 11b66d4755a697031157f0e10dc1898a7d5b6379, declared content b89b0c80bb5cebddade567f31a979aaf42f1d9dd. Current-session STATUS/POLICY/AGENTS/CORE/Frontier/Registry/GATES and finite transfer sources were read; successful main two-architecture checks and full tag activation readback were verified. No local full repository replay is claimed. Local GitHub network access failed; remote branches were inspected via connector API instead. Exact working-identifier issue search returned no match; existing photon branches and predecessor lanes remain untouched.

Deliverable: self-contained English proof, pinned audit, RESULT and PROMO text custody. Canon v91, S1-B, all phase thresholds and existing PRs remain unchanged. Original new text: Apache-2.0.

<!-- ===== comment 1, 2026-09-21T20:18:07Z ===== -->

## Prospective exact-audit pin, before execution

Source blob: `afbd28c3389f3502fa94a3c626bab429552e5077`.
SHA-256: `cf4ce19d5de616a76afe53459a758ae55ae281f2f202b9f1731fc900fa8f37c9`.
Size: 8,905 UTF-8 bytes, 215 lines. Public source readback succeeded; the Git blob hash matches the local text.

Frozen command: `python3 -I -S audit.py`, Python standard library, exact integer/Fraction arithmetic. Success means every assertion passes, exit zero and empty stderr. A failure is retained without changing the pinned source.

Five groups: finite thermal trace with the electric sign and both time shifts; cyclic Fourier/summation-by-parts identities including the midpoint; exact inverse-cubic and tail constants; W/electric Fourier support and winding-current finite lower floor; rational scalar-mixture controls showing that weighted tail tightness and a uniform positive margin do not follow from the new scalar bounds alone.

The universal actual-W conclusions rest on the written finite-transfer and exact-inequality proof, not enumeration of small Gibbs volumes. This audit is NON-CANONICAL, one local x86_64 lane, not a formal P-probe, independent confirmation, two-architecture gate or phase test.

<!-- ===== comment 2, 2026-09-21T20:24:57Z ===== -->

## Result: actual nonlocal bounds, exact midpoint remainder, P1 still OPEN

**PUBLIC; NON-CANONICAL; candidate-T written finite-volume mathematics. No independent review or Canon promotion.**

For the unchanged W measure on every even L>=4, define the signed plane-summed defect trace `D_L(t)=sum_(spatial x) tr[A_L(t,x)+B_L(t,x)]`. The written proof establishes, without a clustering or thermodynamic-limit hypothesis,

```text
0 <= -D_L(t) <= 24*a_L/[(t-1)*t*(t+1)],  2<=t<=L/2,
sum_(d_L(t)>R) |D_L(t)| <= 24*a_L/[R*(R+1)],
sum_(d_L(t)>=2) d_L(t)^2 |D_L(t)| <= 12*a_L.
```

These are bounds AFTER spatial summation, not full-space absolute tensor tails. The unweighted tail decays, but the weighted-tail tightness needed by P1/P2 is not obtained.

The exact positive finite thermal trace, with both electric insertion shifts and its minus sign, gives a positive cyclic exponential mixture `b_L(t)=kappa^2[c_B,L(t)-c_E,L(t)]`. Consequently

```text
Delta_L(q)=sum_(t=1)^(L-1) (1-cos(q*t))*b_L(t),
mathfrak M_full,L=-24*a_L+24*L*b_L(L/2),
Delta_L^mom=a_L+mathfrak M_full,L/24=L*b_L(L/2).
```

The midpoint contribution comes from the exact cyclic second difference of squared minimum-image distance. Dropping it gives the wrong full second moment.

Using the actual positive transfer support and two straight winding-current electric eigenvectors yields the explicit floor

```text
f_L=2^(1-15*L^4)/5^(3*L^3)>0,
f_L <= Delta_L^mom <= a_L,
f_L <= Delta_L(q) <= a_L for every nonzero allowed axis q.
```

This is a genuine all-finite-volume lower bound, but it degenerates to zero. Thus finite axis positivity is automatic at this scope and is not alone evidence of a nonzero limiting phase coefficient. Existing extrapolation protocols and thresholds are not changed.

A rational scalar-mixture control with L=4R has weighted remote mass at least `3*a/128`, despite the unweighted O(R^-2) tail. It demonstrates insufficiency of the scalar estimates for uniform weighted tightness, not a counterexample to the fixed Gibbs model.

### Public custody

- Proof: https://api.github.com/repos/mathorn1973/twist-j/git/blobs/5b17dd1c5fd414eaee108844954b7705efb4a625
- Proof SHA-256: `e52e3a5036ff50bea7c09a3f817283eb76f3509ba806e73a82507400d1fd02ce` (19493 bytes; 330 lines).
- Pinned audit: https://api.github.com/repos/mathorn1973/twist-j/git/blobs/afbd28c3389f3502fa94a3c626bab429552e5077
- RESULT: https://api.github.com/repos/mathorn1973/twist-j/git/blobs/c2e84d2d8d52cd36e6f0544fa762227ed3108789
- PROMO descriptor: https://api.github.com/repos/mathorn1973/twist-j/git/blobs/265b67625756b15327b6df29ab6274f267bcf890

All create-blob hashes match the local text objects; public proof readback succeeded. The prospectively pinned audit passed 5/5 groups: 63 thermal cases, 57 cyclic profiles, 3720 exact scalar inequality cases, support/winding-floor checks, and sign/midpoint/soft-mode controls. Linux x86_64, Python 3.13.5, `python3 -I -S audit.py`, exit 0, empty stderr, 483-byte stdout SHA-256 `3d1015c958c762f09704b22a685b47c517e2d06a331381f3ce7edff808131ded`. No formal P-probe, second architecture or independent confirmation is claimed.

### Exact unresolved boundary

No decaying full spatial weighted tail T_R, sufficient E_R,L or uniform positive limiting midpoint margin was proved. The original P1 inequality, both errors, full S1, actual P2, ordered continuum identification and PHOTON-MASSLESS-PHASE remain unresolved. S1-B is not adopted. No q_min substitution. No branch, commit, PR, merge, release, Canon, Registry, GATES, workflow or existing probe was changed.

<!-- ===== comment 3, 2026-09-21T20:55:59Z ===== -->

## Continuation boundary sharpened by #1134

The attempted volume-independent actual-W lower bound for P_L=L b_L(L/2) was NOT obtained. The finite identities and bounds in this item are unchanged.

New exact inference control: https://github.com/mathorn1973/twist-j/issues/1134 . A six-field covariance family has P_L=1/3 for every even L, all nonzero axis coefficients 1/3, CONTACT, signed hypercubic covariance, unchanged same-face moments, correct separated-time reflection Gram signs, and identically zero remote plane-summed defect tails. Nevertheless its full local limit has Delta=0. The missing full-space weighted trace-moment discrepancy is exactly 8.

This is NOT a W Gibbs counterexample. It shows that even a future uniform midpoint lower bound must not be combined only with the present plane-summed tail estimates to claim the original ordered continuum coefficient. Full spatial summation must be controlled independently. The existing #1130 full-space tail hypothesis is sufficient and is not contradicted.

The precise conditional scalar comparison is |P_L-Delta|<=|a_L-a|+(1/24)sum_z |z|^2|H_L(z)-H(z)|, assuming the actual local-limit P2 moment identity. No sufficient estimate of this error, or actual slow-transfer-rate mass, has been obtained. P1 and the fixed phase remain OPEN; no thresholds or existing probes are changed.

Proof blob: fa4fbbaaf5a8f089155567b19f1af8b50c8eadc7. RESULT: 2ec642cce3c47c77282907d8d7d761930a5d86b1. candidate-T written counter-inference, same-agent exact audit only, no independent acceptance.
