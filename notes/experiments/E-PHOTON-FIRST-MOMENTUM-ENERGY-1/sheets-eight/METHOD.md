# Orientation-labelled aperture exchange on the periodic 8⁴ lattice

NON-CANONICAL finite periodic-trace experiment. The primary rung has all links and plaquettes of the physical model with its exact original action. The six spatial transverse sine polarizations at first momentum are measured separately at all independent Euclidean lags, in addition to their original average and the original auxiliary detector.

## Ensemble and updates

Each state carries a neutral label p for one of the six plaquette orientations. An aperture contains five complete stacks of p-plaquettes. Their coordinates in the p plane are the origin, the two axial midpoints, their sum and the diagonal quarter point. A stack extends over the two complementary directions. Write A for the selected plaquettes, n for the number of parallel physical planes and S for the sum of principal curvature residues −2,…,2 in orientation p **outside** A. At rung j = 0,…,M define

```
W(f) = 2(1+cos(2πf/5))
U_j(f) = (1−(j/M)²) W(f) + 4(j/M)²
h_j(S) = floor(28 j min(|S|,5n)/(M·5n))
π_j(g,p) ∝   ∏_{f outside A} W(f)   ∏_{f in A} U_j(f)   2^h_j(S)
```

Here each product ranges over all lattice plaquettes of the indicated type. At j=0 the label is independent and uniform, so drawing it at each segment leaves the original physical ensemble invariant. The sampler performs a chronological single-link heat-bath scan for the products, split into eight successive segments. Each proposed increment receives a Metropolis correction with ratio 2 raised to the change in h. A negative exponent −k needs k zero random bits. At the open end, four independent uniform shifts of the five marked columns determine the fifth shift by modular closure. Lifting these shifts changes only marked plaquettes. Both the product and the outside-flux bias at that end stay constant, so this conditional move is exact. After each segment, disjoint neighboring rungs exchange the entire pair of field and label. Alternate even and odd rung pairs. The exchange ratio uses the two aperture histograms and their two exterior scores. Products and original Born categorical boundaries use integer pairs in ℤ[φ], including the same-prefix refinement for ambiguous 44-bit cells. At all stages gate inputs are evaluated directly from the physical rung.

The fixture verifies Fourier reconstruction, the local mixed-weight conditional, the exterior score for each local move, unrestricted motion on the open stacks, cached curls and actual exchange odds against the products of all plaquettes on both states. The 7⁴ cold pilot at M=20, H=28 recorded 175 complete journeys in 16,384 sampled sweeps. Two journeys changed the rounded physical sector, one in each spatial direction of change. The stronger quarter/three-quarter endpoint tests below were introduced after that off-target pilot.

## Fixed 8⁴ survey

Use M=24, H=28 and eight exchange segments per full sweep. Each of four independent ladders starts all 25 replicas from cold, hot, spatial +01 winding, or time-space +03 winding, respectively. The seed formula is in `boundary_run.py`. Discard 8,192 sweeps, reset all transport counts, then take 64 blocks of 2,048 full-sweep physical measurements. Preexisting stratified estimates on 8⁴ suggested a strong-sector probability around 6×10⁻⁵. This fixed exposure of 524,288 measurements corresponds to about 31 high-sector measurements at that probability. Autocorrelation can cluster them. The 4,194,304 segment exposures are correlated and may repeat the same configuration. The run prints observed rates, labelled journey counts and independently started ladders. An independent Poisson error calculated from either raw count would be inappropriate.

At each physical segment compute the signed spatial winding averages G₀₁, G₀₂, G₁₂, the mean integer plane flux divided by the number of parallel planes. A low sample has max |G|≤1/4. A strong high sample has max |G|≥3/4, with at least 60% of the parallel integer plane windings having the sign of a maximizing orientation. The reconstruction checks all tied maximizers. Intermediate samples have their own class. Track the last physical state of each labelled field, whether it subsequently reached the fully open rung and the state of that same field on its first return. A strong upward (downward) journey requires low (high) on the last physical exposure before reaching the open end, high (low) on first return. Counts of fields observed to cross in both directions are provided for all physical observations and for these full journeys separately. The rounded-sector counters are secondary. Each successful strong full journey is additionally recorded with its exact segment, persistent field identity and physical departure and return states. The verifier cross-checks these event records against block totals. Native occupancy rates are measured separately once per full sweep and once per segment.

Preserve the existing rank-normalized split/folded R̂≤1.10 gates on the plaquette, holonomies, six fixed and averaged plane diagnostics, signed and squared flux and native/auxiliary correlations through lag four. Also require eight fixed-plane changes in every plane and start, at least two low blocks in both seeded planes, at least 5% acceptance on every bridge in each chain, 20 full physical-open-physical journeys, two returned identities, eight strong low physical measurements and sixteen high open bulk-flux samples per start. The strong-sector test requires whole-journey low-to-high in at least two independent ladders and high-to-low in at least two, plus at least one field actually observed to change both ways on the physical endpoint. The verifier prints both gates. A failure of the strong-sector test leaves this direct experiment unqualified for a native energy claim. A separately qualified stratified experiment may still supply its own physical estimate under its own uncertainty analysis. No samples from other methods enter this run.

## Replay

Place this directory immediately beneath the experiment containing `sampler.cpp` and `analyze.py`. Build with C++17 and GMP, adding local include and library directories if needed.

```
c++ -O3 -std=c++17 boundary.cpp -lgmpxx -lgmp -o boundary
./boundary --selftest
python3 -B boundary_run.py run DATA 8 --binary ./boundary --index 0
python3 -B boundary_run.py run DATA 8 --binary ./boundary --index 1
python3 -B boundary_run.py run DATA 8 --binary ./boundary --index 2
python3 -B boundary_run.py run DATA 8 --binary ./boundary --index 3
python3 -B boundary_run.py analyze DATA 8
```
