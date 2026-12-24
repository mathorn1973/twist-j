# Zenodo 24616012 source audit

NON-CANONICAL. Source read and scoped mathematical derivations. The paper is
an input to the question about a possible discrete analogue.

Anonymous, *The Intrinsic Geometry of Electromagnetism Is the Poincaré
Homology Sphere*, Zenodo preprint, 2026-11-28, CC BY 4.0.
[DOI and record](https://doi.org/10.5281/zenodo.24616012).
[Record metadata](https://zenodo.org/api/records/24616012).
The retrieved PDF is 982831 bytes. Its checksum agrees with the record's
declared MD5 `9b7ac2487a8479c75f3402b2a2a11cb3`. Retrieved bytes have
SHA-256 `042e4de4cad525a66dbae6692657ff031c99121856b6e044081e44c0bf2388a8`.

## Source claim and direct check

**[Preprint statement]** On page 1, the theorem uses the round metric of
radius `R` on the left quotient `S^3/I*`, with `I*` the binary icosahedral
group. It exhibits a global smooth null radiation field. The energy density
is constant and positive, and the Poynting vector has speed `c` relative to
that density. Its flow is along the right Seifert circles. The page 1 corollary
gives `pi R/c` as a common return time. Page 26 gives the shorter exceptional
fiber periods `pi R/(mc)` for `m=2,3,5` and the field period `pi R/c`.

**[Candidate-T direct conditional derivation]** The oriented frame
`X_a(q)=q e_a/R` descends under every finite group of left translations
in `SU(2)`. Its bracket is `[X_a,X_b]=(2/R) eps_abc X_c`. Thus its dual
coframe has `*d theta_a=-(2/R) theta_a`, and each `X_a` has divergence zero.
For `tau=2ct/R`, the fields

```
E   = A(cos(tau) X1 + sin(tau) X2)
c B = A(sin(tau) X1 - cos(tau) X2)
```

satisfy `curl E=-partial_t B` and `curl B=c^(-2) partial_t E` by
substitution. The fields have `E dot B=0` and `||E||^2=c^2||B||^2=A^2`.
The right-handed frame gives `E cross B=-(A^2/c) X3`. Hence `u=eps0 A^2`
and `S=-cu X3` for the supplied Maxwell constitutive units. The right flow
`[q] -> [q exp(-ct e3/R)]` exists on every such left quotient. It returns by
`2pi R/c`, and at `pi R/c` whenever `-1` is in the left group.

## Scope of the source construction

**[Candidate-T conditional nonselection]** Round `S^3` with the trivial left
group already has the displayed field and closed energy paths.
`S^3/{1,-1}` has the same field period and common spatial return time as
the `I*` example. The quotient group affects shorter stabilizer returns.
These examples show that the displayed Maxwell existence and the common
spatial period do not select the binary icosahedral group. Adding integral
homology-sphere conditions would require a separately stated selection
question with all its premises.

**[Candidate-T amplitude freedom]** At fixed metric and group, scaling both
fields by any nonzero real `s` preserves the source-free equations and their
null character. The energy and Poynting vector scale by `s^2`. The paper's
`A_n^2=E_n/(eps0 V)` realizes its chosen energies by amplitude. The asserted
discrete levels require an additional reason to restrict the admitted
amplitudes. The source sets `R=2 hbar c/E*`. Absolute periods depend on
that metric radius and on `c`.

**[Open for TWIST-J]** The above uses a smooth round metric and spatial
Hodge star, with a continuous phase rotation and a local cross product.
An integer cell construction needs its own constitutive pairing, tick law,
local current, and proved relation to this smooth model. This audit covers
the mathematical field and energy-flow construction. The particle
comparisons, the transport groupoid and the physical-existence inference
remain outside this audit.
