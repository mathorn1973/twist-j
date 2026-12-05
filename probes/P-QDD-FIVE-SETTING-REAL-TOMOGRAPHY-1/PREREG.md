# Five-setting real tomography of the selected QDD source

PUBLIC; NON-CANONICAL; P-QDD-FIVE-SETTING-REAL-TOMOGRAPHY-1.
Claim and collision lock: [issue 2187](https://github.com/mathorn1973/twist-j/issues/2187).
Base: Public Canon v119, activation 25a055708bdc3342d6ccd387dbb29b7a02bdfdea.
The proposal was obtained analytically before pinning. This is a proof-first audit of an exposed candidate.

## Equation and claim

Take the marked five-context ETH-QDD-1 source and coarse instruments from DEF-SELECTED-QDD-MEASUREMENT-MODEL, QDD-SELECTED-INSTRUMENT-LAW and QDD-SELECTED-ORDERED-HISTORY. For outcome o at context b use M=P_b on LOW or M=Q_b=I-P_b on HIGH. For a history with Kraus product K, its probability from a normalized source density rho is tr(rho K^sharp K).

1. For distinct contexts a,b and the dark plane D=(span(u_a,u_b))^perp, freeze the full operator identity 15 Pi_D=16 Q_b Q_a Q_b-Q_b. Hence two successive reads yield the dark population as (16 Pr(HH)-Pr(first H))/15, including for complex and mixed preparations.
2. On reading b,a,b,a,... the all-HIGH effect at length n>=1 is Pi_D+16^(1-n)(Q_b-Pi_D). Its maximum excess over the ideal dark effect is precisely 16^(1-n). This finite, controlled experiment needs the prescribed ready pointer, control and archive resources and no replacement of the source between its reads.
3. Two sources have the same probabilities for every marked-context-only record, including finite prefix-adaptive choices and transported free waits, exactly when their real density parts agree in the marked real structure. Ten dark projectors span the real symmetric effects. Any nine dark populations and the source normalization recover the entire real part.
4. Among fixed ordered two-read experiments with full binary-pair histograms from identically prepared sources, the minimum number of settings to separate all real density parts is five. The five directed edges b to (b+1) mod 5 attain it. The lower bound concerns this class of fixed experiments and counts setting pairs, not individual samples.
5. The proof gives an orthogonal conjugate pair invisible throughout the restricted protocol class. A separately supplied common complex phase pulse suffices to complete full complex tomography by repeating the real experiment after that pulse. Its physical availability is an explicit additional assumption.

## Code

The sole exact verifier is the accompanying verify.py, using Python standard-library rational arithmetic with no numerical tolerances or external input. PROOF.md gives the per-operator and all-protocol arguments, including the minimum-setting lower bound. Before the first formal run, push PREREG.md, PROOF.md and verify.py as one immutable commit, freshly fetch the public branch and read all three hashes back. Static syntax checks are allowed precursors. Record the exact command, pin, hashes, stdout and stderr disposition after execution. No new Canon status is assigned by this probe.

## Carrier and data

The complex dimension is four. In marked coordinates G=I-11^T/5. For integer vectors w_0=1 and w_i=-e_i for i=1,...,4, the marked rays have integer Gram matrix w_i^T(5G)w_j=4 on the diagonal and -1 off it. Thus P_i=w_i w_i^T(5G)/4. No sampled laboratory data, fitted threshold, optimized sample or random input is used. Densities are all positive trace-one endomorphisms in this metric. The finite audit works symbolically on effects and therefore tests equalities on all inputs, not merely a list of example densities. For the all-HIGH formula the audit checks n=1 through 8 in each of 20 orders; the all-n and adaptive conclusions have separate proofs.

## Systematics and scope

Histograms from different fixed pairs refer to ensemble repetitions of the same preparation. Each histogram entry records outcomes on one continuing source, with one supplied fresh archive cell per operation. The marked control selects the prescribed coarse Lüders instrument; an additional phase operation, replacement, hidden feedback, or a finer read subsequently coarsened can change the answer. The scalar dark statistic has two terms and need not be nonnegative shot by shot. Nine counts single linear statistics; five counts full two-read experiments. No lower bound is claimed on the number of longer or differently controlled experiments. Complex conjugation, the metric, phases and probability effects are expressed in the same marked real coordinates. An inserted phase pulse is a declared extension, not a free wait.

## Failure thresholds

- F1 fires on any failure of the independent dark projector rank, idempotence, two-order effect identity or any frozen all-HIGH prefix comparison.
- F2 fires on any failure of the reconstruction identities, any collapse of the ten-dimensional span, or any of the ten nine-plus-trace tests.
- F3 fires on a failure of a fixed-cycle pair effect identity or a cycle rank below ten. A fourth two-read setting may not be credited additional independent outputs beyond the derived histogram equations.
- F4 fires on a counterexample to the all-protocol equivalence, the sharp all-HIGH bound, the fixed-setting lower bound, or the complex-extension witness under its stated assumptions. These gates have written proofs. The verifier also audits the nonzero phase sines with rational arithmetic.
- A completed verifier with a failed test, nonzero exit, unexpected stderr, or conflicting architecture output is preserved and reported. There is no tolerance, threshold change, or replacement of a frozen verifier.

## Action layer

This is an exact finite-dimensional inference inside selected ETH-QDD-1. QDD-SELECTED-RECORD provides the pre-existing L5 ordered records and QDD-SELECTED-BORN [D] supplies their L6 occurrence interpretation. Inserting these registered objects yields conditional measurable statements. No new L1-to-L6 lift or physical implementation is assumed. The conclusions do not decide QDD-INSTRUMENT-APPARATUS, QDD-INSTRUMENT-CLASS-COMPLETENESS or QDD-TERMINAL-EVENT-SEMANTICS. In particular a preparation-equivalence theorem for a fixed declared protocol class does not classify complete target-independent apparatus families.
