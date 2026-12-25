# Text of issue #1213

NON-CANONICAL. Copy of <https://github.com/mathorn1973/twist-j/issues/1213>, taken on 2026-12-25.
The text below is unchanged. Bracketed lines in italics mark parts that are stored in their own file.

Title: C-PHOTON-ALL-FREQUENCY-SECTOR-LOWER-N: direct one-sided P1 transfer from the sector bound

<!-- ===== issue body, 2026-09-27T12:56:32Z ===== -->

PUBLIC, NON-CANONICAL. No Canon authority. Owner: A. M. Thorn / photon-all-frequency-sector-lower-20260927. Authorized by the user to try to finish the whole photon argument. The preceding scoped review #1212 is complete at candidate status and is not reused.

Basis: Public Canon v92; current main 2294a75656ea10eeef2e11e04ac31f5d57ffdd8d, validated ancestry, normative hashes and required checks. Exact source chain: #1133 finite thermal positivity and all-frequency identity, proof blob 5b17dd1c5fd414eaee108844954b7705efb4a625; current-main notes/C-PHOTON-SLOW-MODE-SECTOR-MAZUR-N/PROOF.md (#1208/PR #1209). Both are NON-CANONICAL mathematics at their stated scopes. No action or physical lift is supplied by this item.

Collision scan: remote heads were read; exact all-frequency/sector and Delta_L(q)>=P_L issue searches were empty; #1208 comments contained no competing owner. The proposal is an explicitly attributed corollary of existing finite results, not a claim of a new positivity principle or completed photon phase.

One scoped L6 item: derive the exact one-sided chain for every even L>=4 and EVERY allowed nonzero temporal-axis frequency q:

  Delta_L(q) >= P_L := L b_L(L/2) >= Gamma_L,
  Gamma_L := L^-2 sum_(w in F5^3) p_w (E_w R_i)^2.

From #1133, b_L(t) is a positive mixture of r^t+r^(L-t), so b_L(t)>=b_L(L/2). Also Delta_L(q)=sum_(t=1)^(L-1)(1-cos(qt))b_L(t), and the nonzero-character weights sum to L. This proves the first inequality. #1208 proves the second by finite sector-Mazur. Equivalently the sector bound holds for every time, so it can be inserted directly in the same all-frequency identity.

Crucial one-sided limit target: if Gamma_L>=delta-epsilon_L for all sufficiently large even L, with delta>0 and epsilon_L->0, then every already admitted original thermodynamic-first/infrared joint coefficient has Delta>=delta. No equality P_L->Delta, no q_min substitution, and no full-space weighted-moment bridge are needed for this LOWER BOUND alone. Equality of estimators, full tensor restoration/P2 and spectral S7 still require their own hypotheses. Do not claim separate inf b minus sup 25chi is positive when only the infimum of JOINT differences is proved.

An optional source-mixture sufficient bound at the same scope is P_L>=L nu_L([1-1/L,1]), by Bernoulli at L/2. This does not assert any mass in that band for the actual model.

Before scientific computation, freeze and publicly reference a short exact audit as an immutable Git blob, then read back and execute once under an actual 45-second timeout. This is the established notes-only issue/blob audit protocol, not a formal P-probe. Tests: positive rational thermal two-sector matrices with the electric sign; rational scalar mixtures for even L=4..32; the exact polynomial character identity modulo 1+z+...+z^(L-1), not floating cosines; r=1 saturation; explicit exclusion of zero frequency; the normalization kappa^2 L / (kappa^2 L^3)=1/L^2; and the rational slow-band inequality. No Monte Carlo or extrapolation. Any exception/nonzero exit/nonempty stderr/timeout fails the audit without retry.

A passing audit is candidate-C on one architecture; the written all-L proof is candidate-T pending separate review. The actual NONDEGENERATING sector signal Gamma_L remains OPEN unless separately proved. The new result removes an unnecessary equality-bridge obligation from this particular sufficient P1 route; it does not establish P1, full Xi, R3, P2 or the physical photon. No old input or Canon/gate/workflow is changed; no alternate contributor identity is presumed.

<!-- ===== comment 1, 2026-09-27T12:57:45Z ===== -->

Prospective source freeze before scientific execution: Git blob `122478c19f7507a6822da385f76336198e242448` contains the complete exact notes audit. Readback: https://api.github.com/repos/mathorn1973/twist-j/git/blobs/122478c19f7507a6822da385f76336198e242448 .

The frozen tests are rational positive scalar mixtures for all even L=4,...,32, symbolic nontrivial-character identities, r=1 saturation, exclusion of q=0, the 1-1/L slow band, and three fixed two-sector electric matrix fixtures at all even L=4,...,16 and eigenvalue ratios 1,1/2,2/3. The opposite sectors ensure zero global mean. A degenerate-matrix control explicitly shows that Gamma=0 does not force P=0; it is NOT a fixed-W counterexample.

Read back these bytes, then run once with exact integers/Fraction and an actual 45-second subprocess timeout. Require exit zero and empty stderr. Retain first outputs and hashes, including any failure; no retry or edit under this blob. No finite-matrix test supplies the still-missing uniform positive sector signal of the original Gibbs measure.

This uses public immutable Git objects and issue custody, not a formal P-probe or an alternate-author commit.

<!-- ===== comment 2, 2026-09-27T13:01:34Z ===== -->

## Candidate corollary and first exact audit completed

PUBLIC, NON-CANONICAL. For the original finite measure and every allowed NONZERO frequency,

    Delta_L(q) >= P_L := L b_L(L/2) >= Gamma_L,
    Gamma_L := L^-2 sum_w p_w (E_w R_i)^2.

This is an attributed corollary of #1133's positive cyclic thermal mixture and #1208's sector-Mazur theorem. The first inequality follows by subtracting b_L(L/2) in the exact Fourier identity; the nonzero-character weights sum to L. It is false in general at q=0, which is explicitly excluded.

A future bound Gamma_L>=delta-epsilon_L, uniform over the original even volumes, delta>0 and epsilon_L->0, passes directly through every already admitted thermodynamic-first and infrared JOINT profile. For this one-sided scalar lower bound, one need not additionally prove equality P_L->Delta or a full-space weighted bridge controlling that equality. This is not a q_min replacement. Equality/regularity/P2/S7 obligations remain separate. Nor does positivity of the infimum of joint differences automatically prove inf b-25 sup chi>0.

The actual fixed-model Gamma floor remains OPEN. The existing #1210/PR #1211 diagnostic is INCONCLUSIVE with ZERO evidence because its mobility guards failed; its raw values cannot supply the needed bound. The corollary is a shorter sufficient P1 route, not a completed P1 theorem.

Written proof: https://api.github.com/repos/mathorn1973/twist-j/git/blobs/90e95d68859c0c3f8b82c2c7181f0dd900496e3a
Run/result/PROMO: https://api.github.com/repos/mathorn1973/twist-j/git/blobs/acf12638af7d74fdb3a6e2b6f0dc8a37882fd362

The first frozen audit of source blob `122478c19f7507a6822da385f76336198e242448` passed: Linux x86_64, Python 3.13.5, exit 0, no timeout, 409 stdout bytes, empty stderr. Stdout SHA-256 `81ad31eb1a270520f95b3b20e6d6fa6541d928dd5e820503a48fe097f7f094b9`. It checked 45 rational scalar mixtures and 63 two-sector thermal fixtures, with symbolic identities for every nontrivial L-th character. No retry or input edit occurred. These are finite algebraic audits, not fixed-W equilibrium data or independent agents.

Candidate-T proof awaits separate review; finite audit is candidate-C on one architecture. Full Xi/R3, actual positive P1 coefficient, P2 and the physical photon remain open. No Canon, old input, gate, workflow, branch or commit was changed.

<!-- ===== comment 3, 2026-09-27T13:56:29Z ===== -->

## Post-closure reduction: a uniform sector floor forces one-bit-per-face winding roughening

**PUBLIC, NON-CANONICAL; candidate-T written consequence, pending separate review. No new execution.**

This sharpens the remaining fixed-model debt after the all-frequency implication above. It is a necessary condition for the `Gamma_L` route, not a proof that the condition holds.

Retain the exact transfer/path notation of #1208. For one spatial direction `i`, every path state `r_t in S_w` obeys, for every transverse cut position `s`,

```text
F_i(r_t;s)=sum_(x:x_i=s) r_t(x,i) = w_i (mod 5).
```

If `w_i!=0`, every one of the `L` cuts contains at least one occupied `i`-link. Hence

```text
|supp r_t| >= L
```

at every one of the `L` transfer times. Under the exact character expansion of the transfer trace, these occupied links are precisely temporal-spatial plaquettes of the four-dimensional ternary surface. Therefore every complete four-dimensional surface in a sector with `w_i!=0` has

```text
A=|supp n| >= L^2.                                      (R1)
```

The bound is sharp: a time-independent single coordinate winding loop with zero spatial transition surface is one flat `0i` sheet of area `L^2`.

Let `N_w(A)` be the number of admitted complete ternary character surfaces in sector `w` with support size `A`, and let

```text
Q_w=sum_A N_w(A) 2^(-A),   p_w=Q_w/Z.
```

The zero surface gives `Z>=1`. There are at most `6L^4+1` possible support sizes.

Now assume the still-open target

```text
Gamma_L=(1/L^2) sum_w p_w (E_w R_i)^2 >= delta >0.       (R2)
```

Charge conjugation acts within `S_0`, so `E_0 R_i=0`. Also `|R_i|<=L^3` pointwise. Thus

```text
sum_(w!=0) p_w >= delta/L^4.
```

Among the 124 nonzero sectors, at least one `w=w(L)` therefore satisfies

```text
p_w >= delta/(124 L^4).
```

Since `Q_w=p_w Z>=p_w`, pigeonholing the support-size sum and using (R1) gives some `A=A(L)>=L^2` with

```text
N_w(A)
 >= [delta/(124 L^4(6L^4+1))] 2^A.                    (R3)
```

Equivalently,

```text
(log_2 N_w(A))/A
 >= 1 - log_2(124 L^4(6L^4+1)/delta)/A
 = 1-o(1).                                             (R4)
```

So a volume-uniform positive sector signal requires, along some nonzero winding sector and support sizes at least `L^2`, essentially **one full bit of admissible surface entropy per occupied plaquette**. A strict subcritical winding-surface bound of the form

```text
N_w(A) <= exp(o(L^2)) lambda^A,   lambda<2,
```

uniformly for nonzero `w`, would instead force `Gamma_L ->0` and would close this sector route negatively.

This explains why the earlier local/polymer strategy cannot simply be strengthened into a Peierls proof for the desired sign: the desired phase requires rough winding entropy to compensate the bare `2^{-A}` area price. Bounded local insertions are null-homologous and cannot supply (R2); a flat winding insertion alone has area `L^2` and supplies no uniform sector mass.

There is a second debt beyond (R3): surface abundance alone does not force **oriented polarization** `E_w R_i/L` to remain nonzero. The complete missing fixed-model theorem is therefore a winding roughening **plus polarization** statement, exactly at the `Gamma_L` scope already isolated by #1208/#1213.

No Canon status changes. This is not evidence that `Gamma_L>0`; it is an exact necessary entropy threshold for any proof of that assertion.
