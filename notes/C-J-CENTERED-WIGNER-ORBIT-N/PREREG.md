# C-J-CENTERED-WIGNER-ORBIT-N

NON-CANONICAL. No authority. Local owner: Ade, 2026-12-07.

Public comparison basis: `e9cc002eeecc4e572ace35a69bf1ade8873c4060`,
Public Canon v119. Related work is the incubation note
`notes/C-NATIVE-FIBRE-PENTIT-WIGNER-N/` and the sharp-bound question in
issue #1344. This item concerns one specified orbit. Its conclusions were
anticipated during a manuscript review before this local pin. The analysis
is exposed. No claim of a blind public test is made.

1. **Carrier.** Integer column vectors with basis `e_0,...,e_4`, indices
   modulo five. Set `u=(1,1,1,1,1)`, `S e_r=e_(r-1)`, `C=I+S`,
   `v_n=C^n e_0`, `b_n=5v_n-2^n u`, for every integer `n>=0`.
2. **Maps.** Set `j=exp(2 pi i/5)`, `K=Q(j)`, `J=1+j^2`,
   `pi(e_r)=j^(-2r)`. Use the Gross Wigner convention of the attachment,
   scaled by the squared norm of each vector. Total negativity is the sum
   of the absolute values of strictly negative entries. Extend `pi`
   K-linearly only for the separate test of `D e_r=j^(r^3)e_r`.
3. **Predictions.** `pi C=J pi`. The integer kernel is `Z u`.
   For `f(t)=Phi_5(t-1)`, `f(C)v=(sum_r v_r)u`. The raw negativity tends
   to zero and the centered negativity tends to `phi/5`, for this seed.
   In the extension, `pi(u)=0`, `pi(Du)=sqrt(5)`.
4. **Method.** Give an exact Fourier proof for the limits. Check the
   integer polynomial identity on the five basis vectors, the projection
   identity there, the two-point Wigner profile, and the cubic witness
   using standard-library integer arithmetic. This is a local arithmetic
   audit. The limit must follow from the proof, independently of any run.
5. **Falsifiers.** A failed basis identity or kernel argument, a different
   spectral modulus or relative phase invalidating the limit, a wrong
   signed entry of the limiting two-point profile, or a different cubic
   sum rejects the affected claim. No fitted constants or thresholds.
6. **Scope.** L1 algebraic reading of the specified matrices. Other seeds,
   the global negativity minimum and native occurrence are outside scope.
   A public fold or public experiment would require a separate decision.
