# Prospective cubic experiment

NON-CANONICAL. Pin the native action, both measurement algorithms and this grid before starting. The spatial sides are L,L,L with L=4,6,8,10,12. At each L run separate periodic time extents T=2L and 4L. Use all periodic Z5 link configurations with plaquette weight 2(1+cos(2πF/5)). All six ordered transverse magnetic orientations have the same fixed first momentum along a plaquette axis. Per time slice each Fourier sum of sin(2πF/5) is normalized by the square root of spatial volume. Average six autocorrelators and all time origins. Use tan(πF/5) as a second, separately normalized-by-volume interpolator and measure the real symmetrized cross-correlation. Endpoints at t=0 include any zero-transfer contact.

Each size and time has four independent starts (cold, hot, unit spatial winding 01, unit space-time winding 03). Seeds, order, warm-up (2,048 sweeps), recording (64 blocks of 32 samples, two sweeps apart) and written statistics are fixed in run_cubes.py. No thinning, chain removal or tuning following these results. Each sweep uses complete local heat baths, a closed two-column orbit resampling, and center shifts. Analytical probabilities use the positive Born weight on the original orbits. The conditional-flux, Fourier, winding and gauge fixtures in the sampler must pass. Memory and throughput are checked on an off-grid fixture. Compile using a C++17 compiler and GMP. Raw block files are retained individually with hashes. A partial file or nonzero exit does not represent a completed chain.

## Finite-temperature energy and detector weight

For the periodic positive transfer matrix, write the finite-temperature correlation matrix as a sum of positive semidefinite pair contributions at absolute energy difference E, combining the two propagation orders and real detector components. Normalize the time kernel to its equal-time value, K_t=(r^t+r^(T−t))/(1+r^T), r=exp(−E). Use the limits at E=0 and at zero transfer r=0. The positive-lag difference D_t=C(t)−C(t+1) receives neither endpoint for 1≤t<T/2. For one pair, the ratio of successive differences at t=1 is

    H_T(E)=sinh((T−5)E/2)/sinh((T−3)E/2).

It decreases strictly from H_T(0)=(T−5)/(T−3) to zero, by monotonicity of z coth(z). Thus D₂/D₁ for the native sine is a positive weighted mean of H_T. Its inverse gives an upper bound on the smallest strictly positive visible *thermal transition*. It gives no lower bound on that transition. For a chosen cutoff e, D₂−H_T(e)D₁ has nonpositive contribution above e. Below e each positive contribution is bounded above by [H_T(0)−H_T(e)]/4 times the corresponding equal-time weight, since K₁−K₂≤r(1−r)≤1/4. Hence the sharp question of whether the sine sees strictly positive energies below e has the sufficient quantitative test

    fraction of full equal-time weight in (0,e)
       ≥ max(0,4[D₂−H_T(e)D₁] / ([H_T(0)−H_T(e)] C(0))).

Use e=2 asinh(v sin(π/L)) with v=1.5 and 2. These fixed windows shrink with L. A zero reported lower bound leaves sensitivity unresolved. The denominator includes equal-time contact. The fraction is specific to the native sine. The two-channel test trains a vector maximizing D₂/D₁ at even-indexed starts and evaluates it at odd-indexed starts, then reverses the split. Require positive definite training D₁ with smallest to largest eigenvalue ratio above 0.0001. Report both held-out upper bounds. This provides a second search for the lowest visible transition. A single-pole interpretation would require additional spectral isolation.

## Checks on sector sampling and errors

All four starts must finish. Require rank-normalized and folded split Rhat≤1.10 for the mean plaquette, four Polyakov moduli, all six mean-square fluxes, signed mean fluxes, and fixed-plane signed fluxes, plus both autocorrelators and their cross term at lags 0 through 3. A constant sentinel is unresolved. Require at least eight fixed-plane changes per orientation in every chain. Failure retains all data with STOP_MIXING. Report per-start estimates; a stopped group's arithmetic summaries serve only as diagnostics. Passing finite checks gives empirical evidence of sampling. Each temporal extent is tested separately.

Take the maximum of the whole-start SE and within-start SE at block groupings 1,2,4,8,16. Retain the covariance in each signed filter numerator. For the adverse edge estimate use D₂−3 SE divided by D₁+3 SE, requiring resolved positive D₁; for the fraction divide the adverse numerator by adverse upper C(0). Report an unresolved ratio outside the invertible range. These are individual stress envelopes with no claim of simultaneous frequentist coverage. Agreement across temporal extents is a stability diagnostic. Only an independently controlled vacuum projection or bound on excited thermal contamination can turn these into vacuum edges. The previous vacuum result on the 6³ cube is evaluated separately.

## Commands

```sh
c++ -O3 -std=c++17 sampler.cpp -lgmpxx -lgmp -o /tmp/first-momentum-sampler
/tmp/first-momentum-sampler --selftest
python3 run_cubes.py /tmp/first-momentum-sampler /path/to/new/blocks --workers 2
python3 analyze.py /path/to/new/blocks
```

Add the appropriate GMP include and library directories to the compiler search path where needed. NumPy is required for the two-dimensional eigenproblems. Each chain is single-threaded.
