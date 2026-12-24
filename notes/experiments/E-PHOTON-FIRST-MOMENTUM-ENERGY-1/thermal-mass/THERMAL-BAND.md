# A two-sided finite-trace band from the 8⁴ midpoint

Retrospective, non-canonical. Let dμ(E) denote the positive equal-time trace strength of the original transverse sine at energy difference E. Pair each forward and reverse transition. Write z=cosh E, define T_k(cosh E)=cosh(kE) and take dρ=dμ/T₄(z). For 0≤k≤3 this gives C₄₋ₖ=∫Tₖ(z)dρ. The zero transfer eigenvalues may give an additional contact at lag zero.

Set a=1+2vₗ²sin²(π/8), b=1+2vᵤ²sin²(π/8). The polynomial P(z)=(z−a)(b−z) is positive only on (a,b), and its quotient by T₄(z) tends to zero at infinite energy. Thus

```
I=(a+b)C₃−C₂/2−(ab+1/2)C₄ ≤ κ μ({a<z<b})
κ=sup_{a≤z≤b} P(z)/T₄(z).
```

For each of 8192 equal consecutive subintervals [u,v] in [a,b], bound P(z)≤(v−a)(b−u) and T₄(z)≥T₄(u). Use the largest bound, rounded upwards with a floating margin. `thermal_band.py` reports the positive part of (mean(I)−3 error(I))/(κ (mean(C₀)+3 error(C₀))). Compute I on original block vectors, retaining all covariance. For two native anchors take their paired average before computing the uncertainty. Each marginal three-error band uses the frozen experiment error prescription. The displayed sweep of speed intervals is exploratory and has no simultaneous probability calibration.

```
python3 thermal_band.py EXPERIMENT_DIR EXPERIMENT_DIR/joined/results PATH_TO_APERTURE_BLOCKS
```

The dimensionless energies are E=2 asinh(v sin(π/8)). In the qualified joined sample the direct paired-anchor lower fraction is 0.3933 for 0.5<v<1.5 and 0.1695 for 0.75<v<1.5. The respective stratified estimates are 0.4836 and 0.3791. Each applies to the sum of physical periodic-trace transitions in the band. Assigning a level of the vacuum transfer matrix requires its own thermal deprojection.

On the independently qualified 8⁴ aperture experiment, the same two-sided witness gives lower fractions 0.3803 for 0.75<v<1.25 and 0.6215 for 0.75<v<1.5. For 0<v<1.1 the lower fraction is 0.0807. The aperture input may be the four original block streams or their gzip versions.

As a positivity check at the fixed unit-speed reference z₀=1+2 sin²(π/8), the exactly nonnegative midpoint moment ∫(z−z₀)²dρ has a central estimate −0.00012118 and estimated error 0.00013254 in the aperture run. The three-error interval includes zero. The band results apply their uncertainty correction to each complete linear witness, including all lag covariances. This data set does not resolve a single-pole width.
