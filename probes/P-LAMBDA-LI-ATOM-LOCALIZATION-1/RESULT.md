# Positive location and weight recovery for a fixed Li atom

**Status.** Conditional mathematical theorem at L6, proposed for review. No Canon, registry or frontier row changes. All five preregistered gates passed and neither architecture fired a falsifier. [Pin and public readback](https://github.com/mathorn1973/twist-j/issues/2325#issuecomment-7452448830)

Under RH, every exact positive spectral fit to the first N ordinary Riemann Li coefficients has a node of strictly positive weight within

    exp[−N log N + N log log N + O_j(N)]

of the fixed folded angle x_j=atan(1/(2γ_j))/π. For each fixed true atom the proof also recovers its unnormalized mass 2m_j(1−cos(2πx_j)) to absolute error O_j(N⁻²) in the shrinking u-interval of radius N E specified in the preregistration. This is total mass over the occupied nodes in that interval. Constants and the onset of the bounds depend on the chosen atom.

Under RH, for any choice of fitting denominators D_N=4·5^A, a single irrational x_j would force limsup log D_N/(N log N)≥1. A single rational x_j outside the union of admissible grids would force liminf log D_N/(N log N)≥1. Where x_j is an admissible rational, on a subsequence below exponent 1 by a fixed positive margin the exact grid point must itself be occupied for all sufficiently large indices. No arithmetic type of any actual zero is established. If RH fails, some prefix and all its extensions have no positive model.

The normalized Lagrange polynomial kills K=floor((N−3)/2) other leading atoms. Equality of two polynomial moments transfers the strictly positive localizer to every positive candidate measure. Tail bounds use the zero count with multiplicities, so simplicity of zeros is unnecessary. The nested-grid separation enters only after the angular estimate. This complements the separate count of distinct occupied nodes below a moving cutoff. [Full proof](PREREG.md) · [Moving-cutoff probe](https://github.com/mathorn1973/twist-j/issues/2317)

The fixtures checked the native geometric-square moment basis, an exactly summable infinite positive test law, factorial expressions for a second law, spacing for all 36 ordered grid-depth pairs and explicit positive fits with the original dominant atom replaced by a shifted one. The synthetic fixtures verify the algebra. The statements about the true zeros use the analytic proof. The v119 infinite-vector hypothesis retains its registered status. [Execution records](RUN.md)
