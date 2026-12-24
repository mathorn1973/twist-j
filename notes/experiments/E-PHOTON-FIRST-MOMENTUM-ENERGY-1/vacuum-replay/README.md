# Replay of the two cubic vacuum magnetic measurements

NON-CANONICAL. The primary physical observable is the transverse sine of a spatial plaquette on a periodic 6³ spatial cube. This package supports the first and second positive axial momenta, 2π/6 and 4π/6. It contains the five original sine autocorrelation block entries at each momentum for all eight chains and all 96 blocks at each of the two temporal circumferences. The 1,536 block rows in the six-cube analysis are independent of the retrospective L⁴ series.

From this directory run the following command with Python 3.9 or later. The default paths locate the previously supplied `retrospective/vacuum_inputs.json` and `multiplicity/admitted-vacuum.json` in sibling directories.

    python3 replay.py

A relocated copy can supply the two files with `--inputs PATH` and `--admitted PATH`. The included `replay.json` records the expected numerical summary. Every projected file is pinned in `sources.tsv`, together with the original complete stream or report name and SHA-256. Given the original directories, `python3 project.py DIRECT_DIRECTORY SIDECAR_AND_REPORT_DIRECTORY OUTPUT_DIRECTORY` rebuilds the block tables, sufficient statistics and source ledger; it does not perform sampling.

## Scope of the inputs

Each T=36 row preserves the source's raw magnetic block sums and divisor (the hub count). Each T=72 sidecar row preserves its already normalized magnetic block measurements with divisor one. The columns are the original labels m3,…,m7 and m19,…,m23. The original four gate summaries and the earlier cross-check of the purity bridges are in `reports/`.

The replayer first checks every selected mean and error against the original direct and sidecar summaries. Each estimated error is the larger of the across-start standard error and the quadratically aggregated within-start blocked errors, testing coarsening factors 1, 2, 4 and 8. It then evaluates C₃−2yC₂+y²C₁ on each original time-72 block at each momentum, preserving the covariance of the lags. Combined with the previously qualified excitation and purity inputs, the resulting tilted-moment intervals check the inputs to the spectral multiplicity argument. The older raw-purity audit in the included JSON is a summarized independent cross-check. The projected lag files contain no sewing configurations for a new purity simulation.

The original finite-chain tests monitor fixed planes in both replicas, not every parallel plane on the torus. At each T the projected sufficient statistics retain each half-chain mean and sample variance for all 72 original plane traces (signed flux, magnitude and negative indicator for each of 24 tracked planes) and all 32 or 54 physical observables; the counts retain all 24 monitored fixed-plane movements in each chain. At T=72 the same statistics cover all 32 magnetic sidecar observables. They reproduce the original unranked split-chain Rhat and mobility gates. The older data supply no all-plane coherent-flux or Polyakov-modulus gates of the later recovery experiments. Passing the historical gates is conditional evidence for the original law. Conservative three-error envelopes have no assigned joint confidence level.
