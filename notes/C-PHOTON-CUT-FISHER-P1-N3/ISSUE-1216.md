# Text of issue #1216

NON-CANONICAL. Copy of <https://github.com/mathorn1973/twist-j/issues/1216>, taken on 2026-12-25.
The text below is unchanged. Bracketed lines in italics mark parts that are stored in their own file.

Title: C-PHOTON-CUT-FISHER-P1-N3: optimized exact successor

<!-- ===== issue body, 2026-09-27T14:04:08Z ===== -->

PUBLIC, NON-CANONICAL successor to #1214 and #1215. No Canon authority.

Owner session: A. M. Thorn / photon-cut-fisher3-20260927.

#1214 failed on a wrong audit assumption about individual cyclotomic norms. #1215 corrected the mathematics but timed out after 45 seconds because full Q(zeta_5) inverse Fourier reconstruction was redundantly repeated inside all 4^7 grid distributions. Neither predecessor produced scientific stdout or candidate-C evidence.

The scientific theorem remains byte-identical to written proof blob `0e7bb04f3a3d7a2ed2c69d058553d676f71a0390`:
  Gamma_L >= H_L,
  H_L=sum_a [p'_a(0)]^2/p_a,
  H_L >= (4/5)(|C1|^2+|C2|^2),
  H_L>=|C_k|^2,
  C_k=Phi'_k(0),
plus exact five-point Fourier reconstruction. No fixed-model positive floor is claimed.

Frozen audit content is unchanged scientifically:
- all seven independent integer weights in {0,1,2,3}, charge-conjugate partners tied, all five residues nonempty;
- explicit H>0, H=0 with positive Var(F), strict-Jensen controls;
- even L=4..20;
- missing L^-2, wrong Fisher denominator and zero-frequency mutation controls;
- exact Q(sqrt(5)) comparisons for both individual twist derivatives.

Implementation-only optimization, frozen now:
1. For every member of the complete 4^7 grid, compute Gamma, H and |C1|^2,|C2|^2 by direct rational/Q(sqrt5) formulas. Do NOT construct cyclotomic DFT objects in that loop.
2. Run exact Q(zeta_5) forward/inverse DFT only on the three explicit control distributions (positive, balanced-zero, strict-Jensen) and on one fixed grid witness from each residue-weight pattern class. This is sufficient to audit the finite Fourier algebra because the transform identity is linear and separately audited at basis vectors.
3. Independently audit the 5x5 Fourier inversion matrix on each standard basis vector delta_a and the derivative basis vector a*delta_a, a=0..4.
4. Preserve the same 45-second subprocess timeout. No grid reduction, threshold change or float.

Freeze a fresh audit blob, read it back, then execute exactly once. Any failure consumes this successor.

Primary theorem ceiling candidate-T pending separate review. A successful audit is candidate-C on one architecture. The unresolved fixed-model theorem remains a nonzero lower bound on the single-cut twist derivative. Full P1, P2, S7, massless phase and physical photon remain open until that bound is proved.

<!-- ===== comment 1, 2026-09-27T14:05:31Z ===== -->

FINAL OPTIMIZED FREEZE before first execution.

Written theorem: unchanged immutable proof blob `0e7bb04f3a3d7a2ed2c69d058553d676f71a0390`.

Fresh optimized audit:
- Git blob `7ac0d28d1737d2a3c03d8a3c3a288b6ea59df77e`
- bytes 7491
- SHA-256 `f062780cc8dd0ff8d8b8dc5152c518aa23b96788e489e636f90051ef49b5621d`.

The blob was read back through GitHub, written byte-identically, hashed and statically compiled. No scientific execution has occurred.

The full predecessor 4^7 grid is unchanged. Gamma/H/Q(sqrt5) checks run on every grid distribution. Exact Q(zeta5) inversion is separately audited on all ten standard basis/derivative basis vectors and on every explicit control plus frozen grid witnesses. Even-L and mutation ranges remain unchanged. This source will be executed once with the same hard 45-second subprocess timeout.

<!-- ===== comment 2, 2026-09-27T14:09:27Z ===== -->

FIRST OPTIMIZED AUDIT PASSED.

Written theorem blob: `0e7bb04f3a3d7a2ed2c69d058553d676f71a0390`.
Frozen audit blob: `7ac0d28d1737d2a3c03d8a3c3a288b6ea59df77e`, SHA-256 `f062780cc8dd0ff8d8b8dc5152c518aa23b96788e489e636f90051ef49b5621d`.

Environment: Linux x86_64, Python 3.13.5. Hard subprocess timeout 45 s. Completed in 3.688386489 s. Exit 0, no timeout, 478 stdout bytes, empty stderr. stdout SHA-256 `7d3238cb1d0e534f9d34d67ce0ce18ebc58302db80e9793d36fe74a88af7a1f6`.

Exact stdout:

```text
GRID PASS distributions=14175 strict_jensen=14013 zero_H=30
CONTROLS PASS positive_H=5/3 balanced_variance=75/11 strict_Gamma=23/3 strict_H=44/9
FOURIER PASS basis_checks=10 explicit_controls=YES
REAL_SUBFIELD PASS sign_checks=7 Qsqrt5=EXACT
L_FACTOR PASS even_L_checks=9
DENOMINATOR_MUTATION PASS wrong=22/243 correct=2
NONZERO_CHARACTER PASS checks=108 zero_mode_excluded=YES
AUDIT PASS; Gamma>=single_cut_Fisher; twist_derivative_route=EXACT; fixed_model_floor=OPEN; P1=OPEN
```

Scientific disposition:
- candidate-T: written all-L reduction `Gamma_L >= H_L`, Fisher identity, exact discrete-twist derivative bounds and five-point reconstruction, pending separate mathematical review;
- candidate-C: this one-architecture synthetic exact audit only;
- explicit negative boundary: 30 grid distributions and the frozen balanced control show H=0 is compatible with the topology/congruence algebra, including positive cut-flux variance. Therefore the missing positive lower bound is genuinely a fixed-model thermodynamic statement.

Combining only at candidate scope with #1213 gives the sufficient chain
`Delta_L(q) >= Gamma_L >= H_L >= (4/5)(|Phi'_1(0)|^2+|Phi'_2(0)|^2)`
for every allowed nonzero temporal character. A volume-uniform nonzero lower bound on these cut-twist derivatives would close the scalar P1 coefficient. That lower bound is NOT proved here.

No Canon, registry, frontier, gate, P2, S7, full Xi or physical-photon status changes.
