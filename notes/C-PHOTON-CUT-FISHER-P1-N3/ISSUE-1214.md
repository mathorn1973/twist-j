# Text of issue #1214

NON-CANONICAL. Copy of <https://github.com/mathorn1973/twist-j/issues/1214>, taken on 2026-12-25.
The text below is unchanged. Bracketed lines in italics mark parts that are stored in their own file.

Title: C-PHOTON-CUT-FISHER-P1-N: single-cut Fisher reduction of the remaining P1 signal

<!-- ===== issue body, 2026-09-27T13:55:17Z ===== -->

PUBLIC, NON-CANONICAL incubation. No Canon authority or status promotion.

Owner session: A. M. Thorn / photon-cut-fisher-20260927.
Authorized by the user's explicit request to continue toward complete photon closure.

## Authority and collision boundary

Public Canon v92 remains ACTIVE on mathorn1973/twist-j main. STATUS, POLICY, AGENTS, CORE and FRONTIER were reread before this item. The declared tag/content/hash/byte tuple remains unchanged. Current non-canonical main contains the merged current reductions through #1209. #1213 supplies, at candidate scope, the one-sided chain
  Delta_L(q) >= Gamma_L
for every allowed nonzero temporal frequency, where
  Gamma_L=L^-2 sum_(w in F5^3) p_w (E_w R_i)^2.
This item does not alter or promote #1213.

Exact issue/branch searches found no owner for a cut-Fisher, single-cut, twist-response or flux-characteristic reduction. #1208 owns the 125-sector Mazur theorem; #1213 owns the all-frequency lower transfer. This item owns only the reduction below.

## One scoped L6 target

Work in the same finite positive transfer state used by #1208, at spatial and temporal side L. Fix one spatial direction i. For one spatial cut s define the integer cut flux
  F_i(s)=sum_(x:x_i=s) r(x,i).
Let W_i in F5 be the conserved winding label. Exact mod-five Gauss conservation gives
  F_i(s) == W_i mod 5
for every slice and every cut.

Let p_w be the 125 full winding-sector thermal weights and mu_w=E_w R_i. Define
  Gamma_L=L^-2 sum_w p_w mu_w^2.
Let
  p_a=P(W_i=a),
  f_a=E[F_i(0) | W_i=a],
  H_L=sum_(a in F5) p_a f_a^2.

Prove exactly:

1. Spatial translation invariance inside each fixed full winding sector gives
   E_w R_i = L E_w F_i(0).

2. Conditional Jensen under the coarser sigma-algebra generated only by W_i gives
   boxed: Gamma_L >= H_L.
   Thus #1213 implies Delta_L(q)>=H_L at every allowed nonzero temporal frequency.

3. Introduce a one-cut real source h and
   p_a(h)= E[e^(hF) 1{W_i=a}] / E[e^(hF)].
   Global charge conjugation gives E F=0. Therefore
     p'_a(0)=p_a f_a,
   and
     boxed: H_L=sum_a [p'_a(0)]^2/p_a,
   the exact Fisher information of the five cut-sector probabilities under this source.

4. Let zeta=exp(2pi i/5) and
     C_k=E[F zeta^(k W_i)]=E[F zeta^(kF)], k=1,2.
   Charge conjugation gives p_a=p_-a, f_-a=-f_a, and p_0 f_0=0. Put m_a=p_a f_a. Exact five-point Fourier algebra gives
     |C_1|^2+|C_2|^2=5(m_1^2+m_2^2).
   Since p_1,p_2<=1/2,
     boxed: H_L >= (4/5)(|C_1|^2+|C_2|^2).
   In particular H_L>=|C_k|^2 by direct Cauchy for either k.

5. Define the normalized cut-twist source
     Phi_k(h)= E[e^(hF) zeta^(kF)] / E[e^(hF)].
   Then Phi'_k(0)=C_k. Thus a volume-uniform nonzero lower bound on either discrete twist derivative closes the scalar P1 coefficient through #1213, without estimating all 125 sector means separately.

6. Finite Fourier reconstruction:
     p_a=(1/5) sum_(k=0)^4 zeta^(-ka) Phi_k(0),
     m_a=(1/5) sum_(k=0)^4 zeta^(-ka) C_k.
   Therefore the entire one-cut sufficient statistic H_L is determined by five twist partition ratios and their first source derivatives.

## Exact primal/transfer interpretation target

On the character carrier, multiplication by zeta^(kW_i) is the conserved one-form symmetry operator. The proof package must state precisely, without overclaim, that Phi_k is a normalized finite twist insertion. If a primal gauge-field boundary-twist representation is written, derive its sign and seam placement from the Fourier convention instead of assuming a standard formula. Do not call H_L a conventional helicity modulus unless equality to a named standard definition is proved.

## Falsifiers and boundary

Fire the affected candidate if any L power, conditioning inequality, charge-conjugation relation, Fourier coefficient or source derivative is wrong. A finite exact distribution with Gamma<H is a mandatory breaker.

This item does NOT prove H_L is positive uniformly. A symmetric broad cut-flux distribution can make all residue-class means small. The actual fixed-model lower bound remains the research debt. No Monte Carlo output, #1210 diagnostic value or engineering phase result can supply it.

No full Xi/R3 bound, P2, S7, massless-phase or physical-photon conclusion is added. External literature currently found supplies rigorous massless Z_N results only for N large, while recent N=5 evidence is numerical or for modified actions; none is imported as closure.

## Audit discipline

Before first scientific execution freeze one standard-library exact audit as an immutable Git blob and read it back. It must enumerate every rational probability distribution on a finite set of synthetic integer F values from a fixed small grid, subject only to F mod5=W, and verify all identities/inequalities by Fraction plus exact cyclotomic arithmetic in Q(zeta_5). Include:
- distributions with H>0;
- residue-balanced examples with H=0 but Var(F)>0, proving the positivity is not topological;
- full 125-sector refinements whose Jensen inequality is strict;
- all even L=4..20 translation-replicated fixtures;
- mutation controls for the missing L factor, wrong p denominator and q=0 misuse.

Synthetic distributions audit algebra only. They are not fixed-model equilibrium samples.

Primary result ceiling candidate-T for the written all-L proof, candidate-C for the one-architecture finite audit. No branch/commit or alternate contributor identity is presumed; use issue-linked immutable Git blobs unless a separately authorized package is later requested.

<!-- ===== comment 1, 2026-09-27T13:59:06Z ===== -->

PUBLIC, NON-CANONICAL custody freeze before first scientific execution.

Immutable Git objects:
- written proof blob `0e7bb04f3a3d7a2ed2c69d058553d676f71a0390`, 6927 bytes, SHA-256 `d6c05c385d9bec5f919e9b5d474bac4bb5155b43e9ca94a26b0176afe31f0c12`;
- exact audit source blob `cd722e41fb2880a27e50165a93fa2e43c492a2ae`, 8175 bytes, SHA-256 `c2b0a941362b593da8a2e71c69ba3fa680f800c84ea95733e0045ea9ece3a00a`.

Both blobs were read back through the GitHub connector and their exact returned bytes were written to a clean temporary execution location. SHA-256 and byte counts match the values above. The audit source statically compiles. No scientific execution has occurred.

Frozen synthetic grid inside the source: seven independent integer weights in {0,1,2,3}, with charge-conjugate partners tied and all five cut residues required nonempty. Explicit positive, zero-Fisher/nonzero-variance, and strict-Jensen controls are separate. Even-L replication checks use L=4,6,...,20. The first scientific execution will use this exact audit blob once with a real 45-second subprocess timeout. No threshold, grid or source edit is permitted after the run.

<!-- ===== comment 2, 2026-09-27T14:00:18Z ===== -->

FIRST AUDIT FAILED, identifier consumed at this audit scope.

Frozen proof blob: `0e7bb04f3a3d7a2ed2c69d058553d676f71a0390`.
Frozen audit blob: `cd722e41fb2880a27e50165a93fa2e43c492a2ae`.

First execution: Linux x86_64 / Python 3.13.5, no timeout, exit 1, zero stdout, 697 stderr bytes. stderr SHA-256 `3b12713ce499e266eb4b6562783a083a643fb8da25630cc52af2fe7cc161f129`.

The failure occurs in the finite audit's `norm2()` assertion. It assumed that for a general cyclotomic element C in Q(zeta_5), C*conj(C) is rational. That is false: it lies generally in the real quadratic subfield Q(sqrt(5)). The first encountered product had nonzero real-subfield coordinates, so the assertion fired before any scientific stdout.

This is an audit implementation defect, not a falsifier of the written cut-Fisher theorem. In particular the written Parseval identity concerns the sum |C1|^2+|C2|^2, whose sqrt(5) parts cancel. No claim from this failed audit earns candidate-C.

No source will be edited or rerun under #1214. A successor must freeze a new audit using exact Q(sqrt(5)) sign arithmetic for the individual |C_k|^2 comparisons, while preserving the scientific theorem, synthetic grid, thresholds and scope.
