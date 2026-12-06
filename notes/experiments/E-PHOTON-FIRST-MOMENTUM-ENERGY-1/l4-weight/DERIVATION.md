# How much magnetic vacuum strength lies below each energy cutoff?

NON-CANONICAL. On the 4³ spatial cube take the transverse sine at its first axial momentum, π/2. The T=16 and T=128 all-column physical ensembles separately passed all 45 diagnostics and the independent full-transfer purity recovery passed its geometry and control tests. This calculation uses the three velocity cutoffs frozen in the vacuum experiment. Evaluating the covariance-preserving polynomial on these four-cube magnetic blocks and the refined conversion to equal-time weight are retrospective.

From the experiment directory, with NumPy installed, run

    python3 l4-weight/l4_weight.py

The script reads only the pinned T=16 and T=128 published block projections, their original full-stream digest ledger, and the accepted purity and control summaries. It checks the source identities before loading data and replays the two physical orbit qualification gates. A relocated copy accepts `--experiment DIRECTORY`. The reference output is `l4_weight.json`.

Let μ be the probability measure on transfer ratios r=exp(−E) for the original sine acting on the unique vacuum. Its normalization includes all equal-time strength, including any contact at r=0. Nonzero momentum excludes a vacuum–vacuum contribution. Let Mⱼ be its jth moment. The separately derived lⱼ and uⱼ, reproduced from the finite-temperature and purity inputs using the previous vacuum procedure, bound the vacuum moments in common unnormalized units. Thus M₁≥l₁/u₀ and the r-weighted measure ν=rμ/M₁ has mean in [l₂/u₁,u₂/l₁].

Use y=exp(−2 asinh(sin(π/4))), the transfer ratio for the unit lattice speed at the original momentum. Compute C₃−2y C₂+y² C₁ on each retained T=128 block before estimating its error. For an ordered thermal transition with ratio z, the polynomial has value z(z−y)²≥0, including z>1 for the reverse propagation order. Positivity therefore bounds the corresponding forward vacuum integral from above by the full thermal polynomial. Dividing the upper three-error value by l₁ gives V≥Eν[(r−y)²]≥Varν(r). The slightly negative central measured value is within its quoted error.

For a positive energy cutoff E*, write h=exp(−E*) and A={r>h}. Write m₋,m₊ for the lower and upper bounds on the tilted mean. For d=m₋−h>0 Cantelli's inequality yields

    ν(A) ≥ p = d²/(V+d²).

For s=ν(A), the covariance bound on r and the event indicator gives

    Eν[r|A] ≤ m₊ + sqrt(V(1−s)/s).

Jensen's inequality on A gives μ(A)=M₁ s Eν[1/r|A] ≥ M₁ s/Eν[r|A]. The resulting lower bound increases as s increases, so using p on the right is conservative. At the three original velocity cutoffs 1.05, 1.5 and 2, the full equal-time vacuum weights exceed 1.1799%, 76.6075% and 82.9528%, respectively. These are weights of the entire energy window. The oscillator strength of one specific eigenstate requires further information.

Two additional signed filters C₃−h²C₁ and C₂−hC₁ preserve covariance as well. For each signed filter a valid thermal contamination upper bound is the original bound on its positive C₃ or C₂ term, as the contamination in C₁ is nonnegative. Their results appear beside the concentration bound in the reference output. They yield smaller weights here.

The intervals for the T=16 and T=128 moments, the three-error polynomial upper, and the separate three-error purity lower bound are empirical marginal stress envelopes. Every reported inequality for the physical vacuum is conditional on the required envelopes holding together. The 45 checks are diagnostics of the sampled chains. No overall coverage probability or infinite-volume claim is inferred.
