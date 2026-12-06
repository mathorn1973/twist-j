# Refine the thermal remainder with a measured transverse level

NON-CANONICAL. This deterministic supplement uses the two projected heated-eight physical circles and the independently frozen lag and filter list in eight-filters. Its hypotheses include the native mixing gates and a positive three-error lower bound p on neutral purity. All data-dependent inequalities below are consequences of the same finite marginal envelopes. There is no additional statistical fit or assumption of simultaneous coverage.

Normalize the transfer by the vacuum eigenvalue and write tᵢ=rᵢ⁸. Let T=Σ_exc tᵢ, B=Σ_exc tᵢ², so p≤(1+B)/(1+T)². Always T≤R, where R=(1−p)/p for p≤1/2. For p>1/2 take b=(1+√(2p−1))/2 and R=(1−b)/b<1. For d equal states the upper bound on any one t is c_d=(1−p)/(dp+√(d((d+1)p−1))) if p>1/2, and min(1,R/d) otherwise. Momentum and the axial little group give at least twelve states at every transverse level, including any dark one.

## Remainder after a positive witness

An established visible upper energy U supplies twelve independent states with common t≥a=exp(−8U). For any other excited level, select d of its states with common h. We can use d=1 regardless of its actual multiplicity. The remaining eigenvalues have total S. When p>1/2, S<1−12t−dh. Bounding their squared sum by S² gives an upper bound on purity that decreases as S increases: its derivative has the sign of S(1+12t+dh)−(1+12t²+dh²)<0. The bound at S=0 decreases as t increases since t(1+12t+dh)<2t<1. Consequently

    p ≤ (1 + 12 a² + d h²)/(1 + 12 a + d h)².

The right-hand side decreases in h on 0≤h≤(R−12a)/d. Let H_d be the upper endpoint consistent with that inequality and the mass budget. For p≤1/2 use H_d=min(1,(R−12a)/d) without using the monotonic-purity argument. This covers an outsider from any other degenerate multiplet. Its remaining partners simply belong to S. A state inside the witnessed eigenspace obeys t≤c_12. Hence every excited initial index has t≤m=max(c_12,H_1).

For p>1/2 improve the aggregate budget as well. At fixed total T, the numerator of the purity is at most 1+12t²+(T−12t)². This convex expression takes its maximum on a≤t≤T/12 at one of the two endpoints. The endpoint t=a gives T≤12a+H_1. The endpoint t=T/12 gives T≤12c_12. Therefore T≤R′=min(R,max(12a+H_1,12c_12)). For p≤1/2 retain R′=R. The partition ratio is (1+T)/(1+B)≤(1+R′)/(1+12a²).

For a positive filter at T=16 the contribution from a given excited initial state differs from the corresponding T=8 contribution by tᵢ(1+T)/(1+B). It follows that the total excited-initial contribution is bounded by γ times the corresponding T8 filter, with γ=m(1+R′)/(1+12a²). Comparing with the previous γ and retaining the smaller valid coefficient preserves its monotonic benefit. Without a positive witness use γ=min(1,R)(1+R) and the unconditioned sector and second-level floors.

## Edge and residue

Start with a=0. Apply the T16 minus γT8 positive-moment estimates at lags 0,…,4 and the previously frozen contact-free linear/quadratic positive majorants and fixed energy thresholds. A positive cumulative weight under a cut or a positive ratio of vacuum moment envelopes gives the next visible lower ratio a. Apply exactly twelve further refinement rounds, reusing the same marginal moment and filter envelopes throughout. The updates require no new cubic samples or purity estimates. No initial positive witness leaves the baseline bounds unchanged.

The actual first transverse star has t≥a even if the observed star is higher. Applying the d=12 outsider result to the second level then yields t_second≤min(c_24,H_12). A visible upper energy strictly below that floor establishes that the sector's lowest level has native sine strength. Any measured cumulative weight strictly below the second floor belongs to the first level. One can also bound that weight directly from the same separately enclosed monomials, even when all fixed cuts miss the interval between the first two levels. Set b₁=c_12^(1/8), b₂=min(c_24,H_12)^(1/8) and use the existing lag envelopes Lⱼ,Uᵢ, scaled by the T16 vacuum occupation. For each fixed 0≤i<j≤4 and b₂<b₁,

    weight_first / weight_total ≥ max(0, Lⱼ − b₂^(j−i) Uᵢ) / [U₀ b₁^i (b₁^(j−i)−b₂^(j−i))].

Indeed all other levels give nonpositive contributions to this polynomial and the first level's positive contribution per unit weight is bounded by the denominator without U₀. This formula uses independently enclosed marginal monomials at fixed lags rather than estimating a data-selected polynomial on the chains. Multiplying the fraction by L₀ also bounds the absolute native equal-time residue. Equal-energy degeneracies count as one pole with their combined residue.

Run `python3 check.py` and `python3 refine.py SUMMARY RAW ../eight-filters/edge_filters.py`. The rational fixtures exercise generic and saturating spectra, dark/bright orderings, outsiders with multiplicities 1, 2, 12 and 24, p≤1/2 and missing-witness branches. The inference keeps conservative floating-point padding and rejects internally contradictory envelopes. Failed parent gates withhold the cubic result.
