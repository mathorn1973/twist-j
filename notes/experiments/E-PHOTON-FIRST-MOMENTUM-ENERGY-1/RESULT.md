# Magnetic energy and detector weight at the first momentum

NON-CANONICAL finite-volume research. The target is the original transverse spatial plaquette sine at q=(2π/L,0,0) in the periodic four-dimensional Born Z5 link measure. Spatial sides are all L in the cubic measurements. The spatial Fourier sum is divided by √(L³), and the six symmetry-equivalent transverse correlators are averaged. Energy is in inverse lattice time steps. The section on thin geometries uses different spatial boundary lengths.

## Movement of the measured vacuum response between two cubes

For each spatial side, let E₅₀ be the first energy at which the original sine has accumulated at least half of its full equal-time **vacuum** response at q=2π/L. A zero-transfer contact counts in that full normalization and sits at infinite energy. On the measured input envelopes,

    E₅₀(6³) < 1.13 < 1.22 < E₅₀(4³).

On 4³ at most 45.34% is below or at 1.22. On 6³ more than 52.14% is strictly below 1.13. The detector median thus fell by more than 0.09 in lattice units. Each volume's energy is in the same lattice units. This directly orders a feature of the detector distribution on two isotropic cubes. It leaves open whether the sector ground alone carries a fixed fraction, how its energy scales for larger cubes, and whether a massless thermodynamic limit exists. The thresholds and the 4³ comparison polynomial were chosen retrospectively; the datasets and convergence gates were previously fixed. The marginal three-standard-error intervals have no assigned simultaneous coverage. [Derivation and replay](median/README.md) · [Numerical bounds](median/EXPECTED.txt)

The common shrinking window E < 2 asinh(1.5 sin(π/L)) contains more than 76.60% of the total vacuum weight on 4³ and more than 76.21% on 6³. Its respective upper endpoints are approximately 1.84725 and 1.38629. These are cumulative fractions, which allow multiple energies in each window. [Four-cube cumulative calculation](l4-weight/DERIVATION.md) · [Six-cube cumulative calculation](median/README.md)

## The lowest transverse levels on the six-cube

On the spatial 6³ cube, the historical measurements and cubic symmetry enclose both the lowest neutral, charge-odd transverse energy and the lowest energy visible to the original sine at q=π/3. With the vacuum energy set to zero,

    0.77870 < E_sector ≤ E_visible ≤ 0.975050.

The unit-speed lattice reference at this momentum is 2 asinh(sin(π/6)) = 0.962424. In the same convention the interval bounds the dimensionless ratio sinh(E/2)/sin(π/6) between 0.79852 and 1.01414 at this one volume. The energies are ranked **within this symmetry sector at the specified momentum**. At most three distinct sector energies can lie at or below the upper end. The fourth distinct energy, if present, exceeds 0.97563048. The bounds use the original detector without optimizing its shape. Its equal-time vacuum weight includes contact in the denominator.

| Vacuum observation on 6³ | Lower fraction of the full detector response |
|---|---:|
| One of the three lowest distinct sector energies, at E < 0.97563 | 0.05802% |
| The first three, counting only the part at E < 1.12 | 24.04% combined |
| One of the first three, at E < 1.12 | 8.01% on one energy |
| A single energy below 1.20 | 20.598% on one energy |
| All energies below log(4) | 76.21% combined |

The first four bounds are in the [individual-level replay](multiplicity/EXPECTED.txt). The last line is the same-window bound in the [conditional-moment replay](median/EXPECTED.txt), improving the [earlier 71.95% bound](retrospective/historical_results.tsv). An energy's weight is its whole spectral projection, including degeneracy. Different rows can select different energies. The measurements do not determine the weight of the absolute lowest energy. An explicit positive finite transfer model satisfies all the vacuum inequalities used here with both of its two lowest levels dark. The first visible level in that example is third. This proves that these inputs alone cannot improve the rank guarantee to one of the first two; the example concerns the information in the inequalities and does not implement the microscopic Born action. [Derivation](multiplicity/PROOF.md) · [Rational replay](multiplicity/verify.py) · [Dark-level example](multiplicity/DARK.md)

The argument counts six signed momenta and two orthogonal polarizations at each distinct transverse energy. The measured neutral purity limits how many such levels fit. A second, disjoint momentum star consumes part of that same budget. The remaining budget, combined with a signed cubic polynomial of the measured correlators, bounds the energy and the strength of an individual line among the first three. The inference is conditional on the historical purity and correlator error envelopes at finite volume. The three-standard-error displacements have no calibrated joint coverage. The historical long-time measurements passed their original signed fixed-plane and convergence tests. They did not record the later all-plane coherent-flux diagnostic. The visible energy is an edge bound, without a single-exponential fit.

We independently recalculated the archived neutral-purity analysis from 16 streams spanning 1,040 nodes and 1,024 bridges (4,259,840 measured rows). All four raw cohort audit reports and every numeric field of the purity-recovery and admitted-vacuum summaries matched the originals. From all 1,536 original physical spectroscopy block rows at times 36 and 72 we also independently reproduced both momentum stars, the historical convergence tests and the covariance-sensitive polynomial that restricts the first three levels. [Input blocks and numerical replay](vacuum-replay/README.md) At commit 620801703c7451a5ce7fd3c6203e7e926792f644 the rational replay of these published numerical inputs produced the same 865 stdout bytes on Linux aarch64 and x86_64, with SHA-256 438857c533a17125d097c88b1645147ad7d02b5d64d19d07d0ade30f908156ef. This checks the deductions from the measurements. [Historical input and treatment of finite time](retrospective/DERIVATION.md)

## Existence of a vacuum signal at every finite size

For each cubic L≥3 the literal first-momentum sine has positive spectral weight at some finite positive vacuum energy. To see this, write the symmetric physical transfer as T=√W K √W, with positive spatial weight W, normalized temporal link convolution K and positive Perron wavefunction Ω. Let O be the transverse Fourier sine, and set h=√W Ω. Each plaquette character in O uses four distinct links carrying Fourier charge ±1, so K O=2⁻⁴ O. Inserting one unit on a single transverse link gives O proportional to 1−exp(±2πi/L), hence O is nonzero. The inner product ⟨O,K(hO)⟩=2⁻⁴∑ h|O|² is positive. Thus T(OΩ) is nonzero and its spectral projection onto positive transfer eigenvalues is nonempty. Its nonzero momentum excludes the unique vacuum. This argument controls existence at each finite L. It does not locate that signal in a shrinking window or give a volume-uniform soft residue. The prior local-packet bound also applies to the finite Fourier sum, with a constant depending on the detector support. [Earlier finite-packet result](https://github.com/mathorn1973/twist-j/pull/2235)

## Cubic thermal spectroscopy

The first prospectively pinned grid contained 40 independent chains, with four preparations at each of ten geometries. Both 4³ groups passed. All eight groups at L=6,8,10,12 failed their global-winding or other convergence tests. The four-start central energy estimates remained close even where the large-scale winding was trapped. For example, at 6³×12 the coherent 03 flux was near zero for two starts and near opposite units for the other two. Hundreds of changes in individual planes could not detect this failure.

For the prospective sine test, a reported energy is an upper bound on the smallest strictly positive thermal energy difference with nonzero sine matrix element, estimated using the complete periodic-time kernel. The reported strength is a lower bound on the part of the equal-time response below the specified energy, including contact in the normalization. Sampling uncertainties use separate adverse three-standard-error displacements; they carry no joint coverage guarantee. Both energies and matrix elements are required to interpret a small energy difference. For example, two excited states alone can produce an arbitrarily small thermal energy difference with vanishing vacuum matrix element.

| Spatial side | Time | Central edge upper | Adverse edge upper | Equal-time fraction below the v=1.5 cutoff | First-grid mixing |
|---:|---:|---:|---:|---:|---|
| 4 | 16 | 1.3253 | 1.4060 | 9.35% | Passed |
| 6 | 24 | 0.9756 | 1.0323 | 14.47% | Failed |
| 8 | 32 | 0.7476 | 0.7772 | 17.97% | Failed |
| 10 | 40 | 0.6184 | 0.6438 | 18.32% | Failed |
| 12 | 48 | 0.5297 | 0.5590 | 17.25% | Failed |

The cutoff is 2 asinh(1.5 sin(π/L)). Failed rows describe those starting trajectories only. A separate long-time campaign on 4³ ([protocol](VACUUM-CUBE.md), [outcome](long-mixing.txt)) passed its mixing test at T=16 and failed it at T=32, 64 and 128. No vacuum bound is taken from it. In the independent four-cube sampler that draws a complete closed column shift at every sweep, T=16,32,64,128 all passed the 45 winding, correlation and other checks. At T=128, the adverse thermal edge upper is 1.34114. The native sine has at least 0.04133 absolute equal-time weight below 1.84725, or 8.96% of its full response in that trace. At the same cutoff, a two-operator combination trained on two starts shared a positive difference-weighted low-energy cross term with the sine on the other two. Both training/test splits gave normalized lower bounds above 0.115. This tests overlap within the window, with no single-state identification.

The older six L⁴ ensembles supplied 3,072 retained blocks. A retrospectively constructed filter removes exact zero-frequency contributions and contact. At L=6,8,12,16,20,24 its adverse upper bounds on the smallest positive thermal difference are 1.222, 0.958, 0.694, 0.526, 0.418 and 0.353. In the v=1.5 window, its lower proportions of *static susceptibility* range from 37.9% to 47.0%. These older streams contain no coherent-winding diagnoses, and this weighting differs from equal-time weighting. [Selected inputs, derivation and replay](retrospective/DERIVATION.md)

## Four-cube vacuum isolation

At temporal length 16 the first physical purity experiment failed (worst split Rhat 3.1966). An independently pinned recovery sampled 16 complete replica ladders at 33 sewing points each. The exact small control and every prospective 4³ diagnostic passed. The lowest exchange acceptance was 19.89%, each ladder made 31–46 end-to-end round trips and the worst split Rhat was 1.00241. The purity estimate was 0.66824 and its stressed lower end 0.5900493442069963, above the one-half threshold. This permits subtraction of excited thermal pairs in the independently mixed 4³ correlators. [Failed first attempt](purity/L4-result.json) · [Recovered purity](purity-recovery/L4-result.json) · [Recovery protocol](purity-recovery/METHOD.md)

A retrospective two-lag calculation and the twelvefold cubic multiplicity give 0.22912664 < E_sector ≤ E_visible < 1.337. At E < 1.45 the original sine carries more than 12.04% of its full equal-time vacuum weight. The L=4 purity acts at time 16 and gives a much weaker bound on the number of distinct low levels than the L=6 neutral purity measured at time 6. [Four-cube proof and rational replay](four-cube/PACKING4.md)

The prospectively specified time-128 lag comparison places the lowest visible vacuum energy below 1.36949. The shorter times 32 and 64 did not clear that witness. The same T=128 thermal-to-vacuum comparison on the native sine and the independent held-out operator gave lower mixed D₁ cross amplitudes 0.00994 and 0.01243 at the v=1.5 cutoff. These certify a common vacuum transition in each split. The amplitudes have the units of the difference of lag-one and lag-two correlators. [Original vacuum test](vacuum-4-results.tsv) · [Cross-amplitude replay](shared-band/qualified-vacuum.tsv)

## Independent attempts to equilibrate the cubes

Updating complete closed columns on the physical measure admitted all four 4³ time extents, as described above. The same method on larger cubes completed four independent starts at each of 6³×12, 6³×24, 8³×16 and 8³×32. All four groups failed the prespecified convergence criteria. On 8³×32 every stream had at least 3,420 fixed-plane changes in every orientation, yet one wound start had no block in the low coherent-flux sector. The conditional 10³ and 12³ extensions of this protocol were therefore not activated. The original 40-chain grid already measured those sizes. [Complete growing-cube results](growing-orbit-results.tsv) · [Physical four-cube results](orbit-results.tsv) · [Detector weights](orbit-strength.tsv) · [Independent cross-observable test](shared-band/README.md)

A separately pinned replica-exchange method softened selected columns along a ladder of auxiliary measures, measuring only at its physical endpoint. It completed 12 independent chains on 4³×32, 6³×12 and 8³×16. Each group failed its prespecified transport gate. The four chains at 8³×16 made zero end-to-end round trips, with minimum adjacent exchange acceptance 3.32%. A 6³ start made no changes of coherent winding even though all its split-chain statistics fell below 1.10. Higher times and larger sides that depended on these gates remained closed. Replay on the archived projected blocks gives the same results as the complete generator streams. [Ladder protocol](LADDER.md) · [All transport and failure counts](ladder-results.txt)

## Thin-space control

On spatial L×1×1 at infinite time, complete numerical diagonalization of the relevant odd first-momentum transfer block gives both the energy and the native eigenprojector weight. From L=3 to 10 the lowest active energy decreases from 1.58773 to 0.62226. Its fraction of all equal-time weight decreases from 98.70% to 85.65%, and its absolute residue from 0.54373 to 0.21882. The independent primary-coordinate calculation agrees at L=3,4,5 to better than 5.1×10⁻¹³. The L=4 result also matches the prior algebraic intervals. Two spatial directions remain fixed throughout this control. [All eight energies, residues and residuals](thin-spectrum.txt) · [Transfer factorization](THIN-METHOD.md) · [Earlier four-site reference](https://github.com/mathorn1973/twist-j/pull/2231)

## Reproduction and authority

Twenty-two `.npz` data files (in `joined/results/` and `thermal-mass/summary/`) and the picture `eight/winding-8.png` are not stored here, because the public tree admits only text and archives of text. They are in commit 02540f0a0f84503dba4014357e8efba4ac38cd32 of pull request #2333. `joined/replay_compact.py` and `thermal-mass/replay_bands.py` need them.

The thin control was pinned at 7cf10d687593d331a3bd4ef49df706eafaf11622, the first cubes at 3317c9aa304a0bd4decb5a4e53af12bd14be7b3d, long-time compare at 09a2b7136cdbe643f590d58352e99884a51052f5, cut-ladder transport at 14f41f382a09ea3e9fcfa94834e651c2f5c69ca6, full-trace sewing at d553490a2cc38ada44db21d080523d77c00d2ba9, physical four-cube orbits at 59ecd7da18616b9b17d8a5087cc55fcafd8c7968, growing physical orbits at cf42b74ece8acd7571866570fc250d1b043b7903, and the independent purity recovery at 3e73f3316232c744769929cfa5111e23379e04e5. The first-grid directory retains complete blocked outputs. Follow-up magnetic block tables retain the measured lag columns through four, all ancillary diagnostics and the SHA-256 inventory of the complete streams; select_lags.py performs that deterministic projection. “No thinning” in the first grid refers to using all retained readings; its fixed two-sweep recording interval is in the execution pin. Product measures across replica temperatures are restricted to the original physical target when measuring the detector.

PHOTON-MASSLESS-PHASE is open in Public Canon v119. It requires the complete source theorem, its action and observable hypotheses at N=5, any comparison constants, and thermodynamic-limit control. The cubic datasets supply no uniform-in-L vacuum estimate. [Registry at the immutable public revision](https://github.com/mathorn1973/twist-j/blob/25a055708bdc3342d6ccd387dbb29b7a02bdfdea/canon/REGISTRY.tsv)
