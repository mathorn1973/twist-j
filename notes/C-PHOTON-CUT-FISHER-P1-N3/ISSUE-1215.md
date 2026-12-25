# Text of issue #1215

NON-CANONICAL. Copy of <https://github.com/mathorn1973/twist-j/issues/1215>, taken on 2026-12-25.
The text below is unchanged. Bracketed lines in italics mark parts that are stored in their own file.

Title: C-PHOTON-CUT-FISHER-P1-N2: exact real-subfield audit successor

<!-- ===== issue body, 2026-09-27T14:00:37Z ===== -->

PUBLIC, NON-CANONICAL successor to #1214. No Canon authority.

Owner session: A. M. Thorn / photon-cut-fisher2-20260927.

#1214 is consumed by its failed first audit. The failure was a verifier defect: the audit incorrectly required C*conj(C) for a general C in Q(zeta_5) to be rational, whereas it lies in Q(sqrt(5)). No scientific stdout was produced and no candidate-C result was earned. The written proof blob `0e7bb04f3a3d7a2ed2c69d058553d676f71a0390` was not falsified by that failure.

This successor freezes the SAME scientific theorem and scope:
- Gamma_L >= H_L for the single-cut statistic;
- H_L is the Fisher information of five cut-sector probabilities under the one-cut source;
- C_k=E[F zeta^(kF)] = Phi'_k(0);
- H_L >= (4/5)(|C_1|^2+|C_2|^2) and H_L>=|C_k|^2;
- five-point Fourier reconstruction of p_a and m_a;
- no fixed-model positive floor is claimed.

No theorem threshold, synthetic distribution grid, even-L range, interpretation or P1 boundary changes.

The corrected audit must use exact Q(sqrt(5)) arithmetic for individual |C_1|^2 and |C_2|^2. With real m_1,m_2:
  |C_1|^2 = A + B sqrt(5),
  |C_2|^2 = A - B sqrt(5),
where
  A=(5/2)(m_1^2+m_2^2),
  B=(1/2)(m_1^2-m_2^2)+2m_1m_2.
It must compare rational+sqrt(5) quantities by exact sign tests, never floating point. Their sum must equal 5(m_1^2+m_2^2).

Retain the frozen synthetic grid from #1214:
- seven independent integer weights in {0,1,2,3};
- charge-conjugate partners tied;
- all five cut residues nonempty;
- explicit H>0, H=0 with Var(F)>0, and strict-Jensen controls;
- L=4,6,...,20 replication fixtures;
- denominator, missing-L-factor and q=0 mutation controls.

Freeze a new immutable audit blob, read it back, then execute exactly once under a real 45-second subprocess timeout. The same written proof blob may be reused by content identity; this issue records that reuse prospectively. Any further assertion failure consumes this successor.

Primary theorem ceiling remains candidate-T pending separate review. A successful finite audit is candidate-C on one architecture only. Fixed-model positivity of H_L/twist derivative, full Xi, P2, S7, P1, massless phase and physical photon remain OPEN.

<!-- ===== comment 1, 2026-09-27T14:02:22Z ===== -->

SUCCESSOR FREEZE before first execution.

Scientific theorem content is unchanged and reuses immutable written proof blob `0e7bb04f3a3d7a2ed2c69d058553d676f71a0390` from the predecessor by content identity.

Fresh corrected audit blob:
- Git blob `c21841d037b19c73a5361fd03682d049a02b9774`
- bytes: 7850
- SHA-256: `2e4a5fc73fbc3a1893115a10f685e72dbba255af4bdf00dc0c9ef80cef85b6fa`

The blob was read back through GitHub, written byte-for-byte to the temporary execution location, hashed and statically compiled. No scientific execution has occurred.

The only audit implementation change from the consumed predecessor is the replacement of the false rational norm assumption by exact Q(sqrt(5)) formulas/sign comparisons for |C1|^2 and |C2|^2. The seven-weight grid {0,1,2,3}^7, charge-conjugation constraints, even-L range 4..20, explicit controls and mutation tests remain unchanged. First execution will run this exact blob once under an actual 45-second subprocess timeout.

<!-- ===== comment 2, 2026-09-27T14:03:45Z ===== -->

FIRST SUCCESSOR AUDIT DID NOT COMPLETE. Identifier consumed at this execution scope.

Proof blob: `0e7bb04f3a3d7a2ed2c69d058553d676f71a0390`.
Audit blob: `c21841d037b19c73a5361fd03682d049a02b9774`.
First execution: Linux x86_64 / Python 3.13.5, hard subprocess timeout 45 s, timed_out=true, exit code unavailable, stdout=0 bytes, stderr=0 bytes, elapsed 45.046377781 s.

No scientific assertion completed and no candidate-C result is earned. The source is not rerun or edited under #1215.

The likely implementation bottleneck is exact Q(zeta_5) Fourier reconstruction performed inside every member of the full 4^7 synthetic grid. That reconstruction is redundant for the grid inequalities: Gamma>=H and the individual C_k bounds need only rational plus Q(sqrt(5)) arithmetic. A successor may preserve the identical grid and theorem while moving the full cyclotomic inverse-DFT audit to the explicit frozen control distributions only.
